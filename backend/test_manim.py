import asyncio
import sys
from pathlib import Path

# Fix console encoding on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent))

from manim_service.executor import ManimExecutor
from manim_service.templates import MANIM_TEMPLATES

async def main():
    output_dir = Path(__file__).parent / "manim_test"
    executor = ManimExecutor(output_dir=output_dir, quality="l")
    
    code = MANIM_TEMPLATES['pythagorean']
    print("=" * 50)
    print("Testing Manim executor with Pythagorean theorem")
    print("=" * 50)
    
    error_count = 0
    async for event in executor.execute(code, 'test_pythagorean'):
        try:
            print(f"[{event.event}] {event.message}")
        except UnicodeEncodeError:
            print(f"[{event.event}] <unicode message>")
        if event.data:
            try:
                print(f"  data: {event.data}")
            except UnicodeEncodeError:
                print(f"  data: <unicode data>")
        if event.event == "error":
            error_count += 1
    
    # Check if video was generated
    video_path = executor.get_video_path('test_pythagorean')
    if video_path and video_path.exists():
        print(f"\nSUCCESS! Video generated: {video_path}")
        print(f"Size: {video_path.stat().st_size} bytes")
    else:
        print("\nFAILED! No video found")
        error_count += 1
        task_dir = output_dir / 'test_pythagorean'
        if task_dir.exists():
            print(f"Files in {task_dir}:")
            for f in task_dir.rglob('*'):
                try:
                    print(f"  {f.relative_to(task_dir)}")
                except UnicodeEncodeError:
                    print(f"  <unicode path>")
    
    sys.exit(1 if error_count > 0 else 0)

if __name__ == "__main__":
    asyncio.run(main())
