import subprocess
import os

input_dir = "inputs"
expected_dir = "expected"
formatter_cmd = "python ../formatter.py"

for file_name in sorted(os.listdir(input_dir)):
    if file_name.endswith(".in"):
        test_case = file_name.split(".")[0]
        input_path = os.path.join(input_dir, file_name)
        expected_path = os.path.join(expected_dir, f"{test_case}.out")

        with open(input_path, "r") as f:
            code_input = f.read()

        result = subprocess.run(
            formatter_cmd, input=code_input.encode(),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True
        )
        output = result.stdout.decode().strip()

        with open(expected_path, "r") as f:
            expected = f.read().strip()

        if output == expected:
            print(f"{test_case} ✅ Passed")
        else:
            print(f"{test_case} ❌ Failed")
            print("Expected:")
            print(expected)
            print("Got:")
            print(output)
            print("-" * 40)
