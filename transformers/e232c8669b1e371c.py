metadata = {"instance-id": "i-abcdef123", "region": "us-east-1"}
# Python 3 dict.keys() returns a view, not a list.
# To make it subscriptable, it must be explicitly converted to a list.
instance_id = list(metadata.keys())[0]
