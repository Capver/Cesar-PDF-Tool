# Document Processing CLI (Cesar's PDF Tool)

> **Note on Development:** This project was developed entirely by myself and not by AI coding assistants (LLMs). It serves as a foundational demonstration of my understanding of Python scripting, command-line interfaces (CLI), file I/O operations, and unit testing.

#### Video Demo: [Watch on YouTube](https://youtu.be/zyy5se-FExw)

## Architectural Overview
_Cesar's PDF Tool_ is a robust Command-Line Interface (CLI) application engineered for automated document manipulation. Built primarily with the `pypdf` library, the program is designed to replace tedious manual PDF handling with streamlined, repeatable programmatic operations. 

The architecture features a dual-input design: it accepts standard positional command-line arguments for rapid, automated pipeline integration, but automatically falls back to an interactive, user-friendly prompt system if executed without arguments.

## Technical Stack
* **Language:** Python 3
* **Libraries:** `pypdf` (Core PDF engine), `cowsay` (UI formatting), `sys`, `os`
* **Testing:** `pytest` (Unit testing and error handling verification)

## Core System Components

### 1. Data Extraction (`extract`)
Isolates and extracts specific pages or ranges from a source document. 
* **Logic:** Parses user input to handle both single integers and hyphenated ranges, adjusting for zero-index programmatic logic behind the scenes while maintaining a user-friendly 1-index interface.

### 2. Batch Segmentation (`slice`)
Programmatically divides a large PDF into multiple standardized, smaller documents. 
* **Logic:** Iterates through the source file length and dynamically generates dynamically named output files based on a user-defined page limit, automatically handling remainder pages for asymmetric splits.

### 3. Stream Insertion (`insert`)
Injects an external PDF document seamlessly into the middle of a target PDF.
* **Logic:** Utilizes `PdfWriter` merging capabilities to precisely locate the insertion index and append the secondary file object without corrupting the original document's metadata.

### 4. Document Concatenation (`join`)
Merges an indefinite number of disparate PDFs into a single, unified pipeline output.
* **Logic:** Leverages Python's `*args` to accept a dynamic number of file paths, verifying file existence via the `os` module before executing the concatenation sequence.

## Error Handling & Testing
The system includes comprehensive bounds checking and type validation. A dedicated `test_project.py` suite utilizes `pytest` to simulate edge cases, ensuring the system exits gracefully (via `sys.exit`) rather than crashing when presented with invalid file types, out-of-bounds page requests, or incorrect data types.

## How to Run Locally


1. **Clone the repository:**
```
git clone https://github.com/Capver/Cesar-PDF-Tool.git
cd Cesar-PDF-Tool
```
2. **Set up a virtual environment:**
```
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate
```
3. **Install dependencies**
```
pip install -r requirements.txt
```
4. **Run the application (Interactive Mode):**
```
python pdf_tool.py
```
5. **Run the application (CLI Pipeline Mode) example:**
```
python pdf_tool.py extract source.pdf 2-5 output.pdf
```
6. **Run Unit Tests:**
```
pytest test_pdf_tool.py
```

_Developed as the final project for Harvard's CS50x._