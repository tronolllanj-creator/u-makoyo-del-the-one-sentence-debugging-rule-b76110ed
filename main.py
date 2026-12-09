"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint that writes a single debugging rule to entry.txt in the designated output directory.
"""

import os
import pathlib

LINE = "Never keep a fix you cannot explain; revert it, reproduce the bug, and reapply only when you know why, or buy technical debt with interest."


def main() -> None:
    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = pathlib.Path(output_dir_env)
    
    content = LINE + "\n"
    
    # Validate before writing
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Ensure primary output directory exists and write
    output_dir.mkdir(parents=True, exist_ok=True)
    primary_path = output_dir / "entry.txt"
    primary_path.write_text(content, encoding="utf-8")
    
    # Best-effort write to /output/entry.txt if output_dir is not /output
    if output_dir.resolve() != pathlib.Path("/output").resolve():
        try:
            fallback_dir = pathlib.Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            fallback_path = fallback_dir / "entry.txt"
            fallback_path.write_text(content, encoding="utf-8")
        except Exception:
            pass
            
    print(f"{primary_path} {len(content)}")


if __name__ == "__main__":
    main()
""
