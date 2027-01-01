from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parents[1] / "models" / "pages" / "Voice_Assistant.py"), run_name="__main__")
