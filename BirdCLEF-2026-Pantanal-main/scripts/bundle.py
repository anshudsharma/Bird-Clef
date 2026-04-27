import stickytape

output = stickytape.script_plus_path(
    "src/main.py", 
    add_python_paths=["src"]
)

with open("final_submission.py", "w") as f:
    f.write(output)

print("✅ Successfully bundled your team's code into final_submission.py")