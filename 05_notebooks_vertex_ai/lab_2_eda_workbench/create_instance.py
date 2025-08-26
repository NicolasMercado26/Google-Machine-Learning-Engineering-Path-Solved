from google.cloud import notebooks_v1
from google.cloud.notebooks_v1 import Runtime, VirtualMachine, VirtualMachineConfig, LocalDisk, LocalDiskInitializeParams, CreateRuntimeRequest

#google.cloud.notebooks.v1.Instance
#https://cloud.google.com/vertex-ai/docs/workbench/reference/rpc/google.cloud.notebooks.v1

project_id = "qwiklabs-gcp-01-2c42be66e4e6"
region = "us-east1"
runtimeId = "lab-workbench"
parent = f"projects/{project_id}/locations/{region}"
name = f"projects/{project_id}/locations/{region}/runtimes/{runtimeId}"
config = VirtualMachineConfig(
    machine_type="e2-standard-4",
    data_disk=LocalDisk(
        initialize_params=LocalDiskInitializeParams(
        disk_size_gb=100)
    )
)
vm = VirtualMachine(virtual_machine_config=config)
runtime = Runtime(
    virtual_machine=vm
)
request = CreateRuntimeRequest(
    parent=parent,
    runtime_id=runtimeId,
    runtime = runtime
)
client = notebooks_v1.NotebookServiceClient()
operation = client.create_runtime(request=request)
print(operation.result)

# I recommend using the GUI