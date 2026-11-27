#!/usr/bin/env python3
"""
Master Build and Render Pipeline
Renders all 6 scenes at 1080p (1920x1080, 60fps) and losslessly concatenates
them into the final submission video '_Video.mp4'.
"""

import subprocess
import os
import sys
import time

SCENES = [
    ("scene1_intro.py", "Scene1Intro"),
    ("scene2_linear_combinations.py", "Scene2LinearCombinations"),
    ("scene3_linear_dependence.py", "Scene3LinearDependence"),
    ("scene4_linear_independence.py", "Scene4LinearIndependence"),
    ("scene5_worked_example.py", "Scene5WorkedExample"),
    ("scene6_summary_credits.py", "Scene6SummaryCredits"),
]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
MEDIA_DIR = os.path.join(ROOT_DIR, "media", "videos")
FINAL_OUTPUT = os.path.join(ROOT_DIR, "_Video.mp4")

def render_scenes():
    rendered_files = []
    print("=" * 60)
    print("Starting 1080p Manim Rendering Pipeline for M3 Project")
    print("=" * 60)
    
    for script, scene_class in SCENES:
        script_path = os.path.join(BASE_DIR, script)
        module_name = script.replace(".py", "")
        expected_output = os.path.join(MEDIA_DIR, module_name, "1080p60", f"{scene_class}.mp4")
        
        print(f"\n>>> Rendering {scene_class} from {script} at 1080p60...")
        start_t = time.time()
        
        cmd = [
            "manim",
            "-qh",
            script_path,
            scene_class
        ]
        
        ret = subprocess.run(cmd, cwd=ROOT_DIR)
        if ret.returncode != 0:
            print(f"Error rendering {scene_class}!")
            sys.exit(1)
            
        elapsed = time.time() - start_t
        print(f"✓ Rendered {scene_class} in {elapsed:.1f}s -> {expected_output}")
        rendered_files.append(expected_output)
        
    return rendered_files

def concatenate_videos(video_files):
    print("\n" + "=" * 60)
    print("Losslessly concatenating all 6 scenes into _Video.mp4")
    print("=" * 60)
    
    concat_list_path = os.path.join(BASE_DIR, "concat_list.txt")
    with open(concat_list_path, "w") as f:
        for v in video_files:
            f.write(f"file '{v}'\n")
            
    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_list_path,
        "-c", "copy",
        FINAL_OUTPUT
    ]
    
    ret = subprocess.run(cmd)
    if ret.returncode != 0:
        print("Error during FFmpeg concatenation! Trying re-encoding concat...")
        cmd_reencode = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", concat_list_path,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            FINAL_OUTPUT
        ]
        subprocess.run(cmd_reencode, check=True)
        
    print(f"\n🎉 Successfully created final video: {FINAL_OUTPUT}")
    
    # Probe duration and details
    probe_cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration,size:stream=width,height,r_frame_rate",
        "-of", "default=noprint_wrappers=1",
        FINAL_OUTPUT
    ]
    subprocess.run(probe_cmd)

if __name__ == "__main__":
    rendered = render_scenes()
    concatenate_videos(rendered)
