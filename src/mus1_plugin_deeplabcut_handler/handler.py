from __future__ import annotations

from datetime import datetime
from typing import Dict, Any, List

from mus1.plugins.base_plugin import BasePlugin
from mus1.core.metadata import PluginMetadata, ExperimentMetadata, ProjectState


class DeepLabCutHandler(BasePlugin):
    def plugin_self_metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="DeepLabCutHandler",
            date_created=datetime.now(),
            version="0.1.0",
            description="Loads DeepLabCut CSV/H5 and exposes tracking data for downstream analysis.",
            author="MUS1 Team",
            readable_data_formats=["dlc_csv", "dlc_h5"],
            analysis_capabilities=["load_tracking_data"],
            plugin_type="importer",
            supported_experiment_types=["OpenField", "NovelObject", "EZM"],
        )

    def readable_data_formats(self) -> List[str]:
        return ["dlc_csv", "dlc_h5"]

    def analysis_capabilities(self) -> List[str]:
        return ["load_tracking_data"]

    def validate_experiment(self, experiment: ExperimentMetadata, project_state: ProjectState) -> None:
        return None

    def analyze_experiment(self, experiment: ExperimentMetadata, data_manager, capability: str) -> Dict[str, Any]:
        return {"status": "failed", "error": "Not implemented in scaffold", "capability_executed": capability}


