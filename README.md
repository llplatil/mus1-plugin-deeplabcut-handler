# mus1-plugin-deeplabcut-handler

DeepLabCut handler plugin for MUS1 (public). Provides capability identifiers to load DLC CSV/H5 and expose tracking data.

Install (dev):

```bash
pip install -e /path/to/mus1-plugin-deeplabcut-handler
```

Entry point:

```toml
[project.entry-points."mus1.plugins"]
DeepLabCutHandler = "mus1_plugin_deeplabcut_handler.handler:DeepLabCutHandler"
```
