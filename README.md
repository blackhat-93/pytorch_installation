# PyTorch Installation Helper 🔧

**3 hours. 15 different PyTorch/CUDA/Python combinations. None worked.** 😤

This repo helps you answer: *What do I do now?* 🧐

![Version dependency graph](version_dependency_graph.png)

## Quick Start

1. **📊 Review the dependency graph**: Open `version_dependency_graph.pdf` and explore the version dependencies. Click hyperlinks for detailed explanations.

2. **📝 Plan your versions**: Pick a starting node and fill out version requirements for the rest (see `worked_examples.pdf` for examples).

3. **⚙️ Update configuration**: Modify `pyproject.toml` with your chosen PyTorch/CUDA/Python combination.

4. **✅ Install and verify**:
   ```bash
   pip install uv
   uv sync --extra <your-chosen-optional-dependencies-group>
   uv run torch_cuda_check.py
   ```

## Success?

**If you see lots of ✓✓✓ with no errors:** Congratulations! 🎉

**Otherwise:** ⚠️
- 🔍 Review the error messages
- 🔧 Double-check your system-wide CUDA driver and CUDA toolkit installation
- 😔 If you ended up with an unsatisfiable graph, my condolences... but at least you can now quit in peace!

## References 📚

- **🔌 CUDA ↔ GPU**: [Compatibility Matrix](https://en.wikipedia.org/wiki/CUDA#GPUs_supported)
- **⚙️ CUDA ↔ Driver**: [Compatibility Matrix](https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html#id6)
- **🔥 CUDA ↔ PyTorch ↔ Python**: [Compatibility Matrix](https://github.com/pytorch/pytorch/blob/main/RELEASE.md#pytorch-cuda-support-matrix)