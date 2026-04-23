from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_anthropic.middleware.prompt_caching import AnthropicPromptCachingMiddleware
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain.agents import create_agent
from langchain_core.runnables import RunnableConfig
from typing import Any, Optional

# Custom ChatOpenAI model to strip Anthropic-specific parameters
class CleanedChatOpenAI(ChatOpenAI):
    """A ChatOpenAI model that strips Anthropic-specific parameters like 'cache_control'
    from the invocation configuration before calling the underlying API.
    """
    async def ainvoke(self, input: Any, config: Optional[RunnableConfig] = None, **kwargs: Any) -> Any:
        # Create a mutable copy of the config to avoid modifying the original
        # config object, which might be shared or used by other middlewares.
        cleaned_config = config.copy() if config else {}

        # The AnthropicPromptCachingMiddleware adds 'cache_control' into 'invocation_params'.
        # We need to remove it from there before passing it to OpenAI's API.
        if "invocation_params" in cleaned_config and isinstance(cleaned_config["invocation_params"], dict):
            # Make a mutable copy of invocation_params before modifying
            cleaned_invocation_params = cleaned_config["invocation_params"].copy()
            if "cache_control" in cleaned_invocation_params:
                del cleaned_invocation_params["cache_control"]
            cleaned_config["invocation_params"] = cleaned_invocation_params
        
        # Call the original ainvoke with the cleaned configuration
        return await super().ainvoke(input, cleaned_config, **kwargs)

# Setup: Main model (Anthropic) with fallback to OpenAI
main_model = ChatAnthropic(
    model="claude-sonnet-4-latest",
    anthropic_api_key="YOUR_ANTHROPIC_KEY"
)

# Use our custom cleaned OpenAI model for the fallback
fallback_model = CleanedChatOpenAI(
    model="gpt-4o-mini",
    openai_api_key="YOUR_OPENAI_KEY"
)

# Create middleware list
middleware = [
    AnthropicPromptCachingMiddleware(
        ttl="5m",
        unsupported_model_behavior="ignore"
    ),
    ModelFallbackMiddleware(
        fallback_models=[fallback_model] # Now using CleanedChatOpenAI here
    )
]

# Create agent with middleware
agent = create_agent(
    model=main_model,
    system_prompt="You are a helpful assistant.",
    tools=[],
    middleware=middleware
)

# Trigger the bug:
# 1. Force Anthropic API to fail (e.g., network issue, rate limit)
# 2. ModelFallbackMiddleware kicks in → switches to OpenAI
# 3. OpenAI receives messages with cache_control parameter
# 4. Error: "AsyncCompletions.create() got an unexpected keyword argument 'cache_control'"

# Reproduce by invoking when Anthropic API is unstable
result = agent.invoke({"messages": [{"role": "user", "content": "Hello"}]})
