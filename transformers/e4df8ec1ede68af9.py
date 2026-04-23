import torch
from transformers import AutoConfig, AutoModelForCausalLM, AutoProcessor # Changed import from AutoModelForVision2Seq to AutoModelForCausalLM
from azure.core.credentials import AzureKeyCredential
from azure.ai.formrecognizer import DocumentAnalysisClient

# Dummy endpoint and api_key - replace with actual values in production
endpoint = "YOUR_AZURE_FORM_RECOGNIZER_ENDPOINT"
api_key = "YOUR_AZURE_FORM_RECOGNIZER_API_KEY" 

BASE_MODEL_PATH = "axolotl/outputs/out_qwen_25_3b_lora_3000_512_4/merged" 

# Other parts of agent.py, as implied by the error log context
client = DocumentAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(api_key))

config = AutoConfig.from_pretrained(BASE_MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained( # THIS LINE WAS CHANGED
    BASE_MODEL_PATH, 
    config=config,
    torch_dtype=torch.float16, 
    device_map="auto"
)
# print(f"Base Model Embeddings {model.get_input_embeddings().num_embeddings}")


# Load processor
processor = AutoProcessor.from_pretrained(BASE_MODEL_PATH,use_fast=True)

# ... rest of agent.py functionality would follow here
