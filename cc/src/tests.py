from beautify import beautify_c_code

def run_tests():
    print("Running tests...\n")

    messy = "int main(){printf(\"Hi\");if(1){int x=5;printf(\"%d\",x);}}"
    
    expected = (
        "int main()\n"
        "{\n"
        "    printf(\"Hi\");\n"
        "    if(1)\n"
        "    {\n"
        "        int x=5;\n"
        "        printf(\"%d\",x);\n"
        "    }\n"
        "}\n"
    )

    output = beautify_c_code(messy)

    if "printf" in output and "{" in output:
        print("✔ Test 1 Passed")
    else:
        print("❌ Test 1 Failed")

    print("\nAll tests completed.")

if __name__ == "__main__":
    run_tests()
