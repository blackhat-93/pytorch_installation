"""
This script checks cross-compatibility between PyTorch CUDA, system CUDA Toolkit, and GPU driver.
"""

import torch
import subprocess

# Print PyTorch properties
print("\n" + "=" * 50)
print("PYTORCH PROPERTIES:")
print("=" * 50)
print("PyTorch version:", torch.__version__)
print("✓✓✓ CUDA version that is bundled with this PyTorch:", torch.version.cuda, "✓✓✓")
print("Architectures that this bundled CUDA is compatible with:", torch.cuda.get_arch_list())

# Check GPU driver version and CUDA capability (nvidia-smi)
print("\n" + "=" * 50)
print("GPU DRIVER VERSION AND SUPPORTED CUDA VERSION:")
print("=" * 50)
try:
    result = subprocess.run(["nvidia-smi"], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        cuda_version_found = False
        driver_version_found = False
        driver_version = None
        for line in result.stdout.split("\n"):
            # Look for Driver Version
            if not driver_version_found and "driver version" in line.lower():
                # Extract the driver version (usually SMI header)
                driver_version = line.lower().split("driver version:")[1].split()[0]
                print(f"GPU Driver version: {driver_version}")
                driver_version_found = True
            # Look for CUDA Version
            if not cuda_version_found and "cuda version" in line.lower():
                cuda_version = line.lower().split("cuda version:")[1].split()[0].strip()
                print(f"✓✓✓ GPU Driver fully supports CUDA up to version: {cuda_version} ✓✓✓")
                print("  Note: GPU Driver still supports CUDA with minor versions above this")
                print("        via Minor Version Compatibility, but check docs for caveats.")
                cuda_version_found = True
except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
    print("✗ Could not determine GPU driver CUDA support (nvidia-smi not available)")

# Check for System-wide CUDA Toolkit installation (nvcc)
print("\n" + "=" * 50)
print("SYSTEM-WIDE CUDA TOOLKIT VERSION:")
print("=" * 50)
cuda_toolkit_installed = False
cuda_toolkit_version = None
try:
    result = subprocess.run(["nvcc", "--version"], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        # Extract version from nvcc output
        for line in result.stdout.split("\n"):
            if "release" in line.lower():
                cuda_toolkit_version = line.lower().split("release")[1].split(",")[0].strip()
                print(
                    f"✓✓✓ System-wide CUDA Toolkit version (from nvcc): {cuda_toolkit_version} ✓✓✓"
                )
                cuda_toolkit_installed = True
                break
    else:
        raise subprocess.CalledProcessError(result.returncode, "nvcc")
except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
    print("INFO: System-wide CUDA Toolkit not installed (nvcc not found)")
    print("      This is fine for running PyTorch - PyTorch bundles its own CUDA runtime")

# Compatibility check between PyTorch CUDA and System CUDA Toolkit
if cuda_toolkit_installed and torch.version.cuda:
    print("\n" + "=" * 50)
    print("PYTORCH CUDA AND SYSTEM CUDA TOOLKIT COMPATIBILITY CHECK:")
    print("=" * 50)
    pytorch_cuda = torch.version.cuda
    # Extract major.minor version for comparison
    try:
        pytorch_major_minor = ".".join(pytorch_cuda.split(".")[:2])
        toolkit_major_minor = ".".join(cuda_toolkit_version.split(".")[:2])

        if pytorch_major_minor == toolkit_major_minor:
            msg = (
                f"✓ PyTorch CUDA ({pytorch_cuda}) matches "
                f"System Toolkit ({cuda_toolkit_version})"
            )
            print(msg)
            print("  No compatibility issues expected")
        else:
            print("INFO: Version mismatch detected between PyTorch CUDA and System CUDA Toolkit:")
            print(f"  PyTorch CUDA version: {pytorch_cuda}")
            print(f"  System CUDA version: {cuda_toolkit_version}")
            print("  Note: PyTorch uses its bundled CUDA libraries, not system Toolkit")
            print("  This is usually fine, but watch for warnings or errors")
            print("  If issues occur, check library loading priority in LD_LIBRARY_PATH")
    except Exception:
        print(f"PyTorch CUDA: {pytorch_cuda}, System Toolkit: {cuda_toolkit_version}")
        print("  (Could not parse versions for detailed comparison)")


# Confirm GPU device availability
print("\n" + "=" * 50)
print("GPU DEVICE AVAILABILITY CONFIRMATION:")
print("=" * 50)
print("GPU name (device 0):", torch.cuda.get_device_properties(0).name)
if torch.cuda.is_available():
    print(f"✓✓✓ Is GPU device available for PyTorch? {torch.cuda.is_available()} ✓✓✓")
    print(f"✓✓✓ Here is a random test tensor on the GPU device: {torch.randn(1).cuda()} ✓✓✓")
else:
    print(f"✗✗✗ Is GPU device available for PyTorch? {torch.cuda.is_available()} ✗✗✗")
