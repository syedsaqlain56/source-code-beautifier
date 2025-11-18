
# **C Code Formatter**

A lightweight C-based tool that automatically formats messy or unstructured C source code into a clean, readable, and properly indented version.

✔ Reads any C file
✔ Fixes indentation
✔ Adds spacing
✔ Removes unnecessary newlines
✔ Saves output into `formatted.c`
✔ Includes sample messy files
✔ Includes test cases & test runner

---

## 🚀 **Features**

* Automatic indentation correction
* Cleans and structures messy C code
* Simple CLI command usage
* Test suite for verifying formatting
* Beginner-friendly and fast

## 🛠️ **How to Run**

### **Format a C file**

```
python src/formatter.py samples/messy1.c
```

Output will be saved as:

```
formatted.c
```

### **Run all tests**

```
python -m unittest discover tests
```

---

## 📸 **Example**

**Input (messy C code):**

```
int main(){printf("Hello");if(1){int x=5;printf("%d",x);}return 0;}
```

**Output (formatted):**

```
int main() {
    printf("Hello");
    if (1) {
        int x = 5;
        printf("%d", x);
    }
    return 0;
}

```
## 📘 **Why This Project?**

This project is designed for learning:

* File handling
* String processing
* Code formatting logic
* Writing test cases
* Building a clean CLI tool


Agar chaho toh isme badges, images, ya demo GIF bhi add kar sakta hoon.
