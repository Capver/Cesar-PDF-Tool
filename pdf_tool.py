from pypdf import PdfWriter, PdfReader
import sys, os, cowsay

def main():
    if len(sys.argv) == 1:
        start = input("Welcome to Cesar's PDF tool! Which tool would you like to use? Choose: Extract, Slice, Insert, Join. For explanations, say \"help\"\n").lower()
        if start == "extract":
            source_pdf = input("What is the source PDF you would like to extract pages from?\n")
            pages = input("What is/are the page(s) you would like to extract? If more than one, specify with the format of \"1-3\" (first page \"-\" last page)\n")
            output_pdf = input("How would you like to name the output PDF?\n")
            extract(source_pdf, pages, output_pdf)
            print("Your PDF is ready!")
        if start == "slice":
            source_pdf = input("What is the source PDF you would like slice?\n")
            pages = input("What is the maximum number of pages each PDF should have?\n")
            output_pdf = input("How would you like to name the output PDF?\n")
            slice(source_pdf, pages, output_pdf)
            print("Your request is ready!")
        if start == "insert":
            source_pdf = input("What is the source PDF you would like to insert another PDF into?\n")
            inserted_pdf = input("What is the PDF you would like to insert into another?\n")
            insertion_page = input("After what page would you like to insert the new PDF?\n")
            output_pdf = input("How would you like to name the output PDF?\n")
            insert(source_pdf, inserted_pdf, insertion_page, output_pdf)
            print("Your PDF is ready!")
        if start == "join":
            output_pdf = input("How would you like to name the output PDF?\n")
            args = []
            while True:
                arg = input("What PDF would you like to join? Type \"done\" when you are finished adding PDFs!\n")
                if arg == "done":
                    break
                args.append(arg)
            join(output_pdf, *args)
            print("Your PDF is ready!")
        if start == "help":
            cowsay.fox("In Cesar's PDF tool, we have 4 functionalities: Extract, Slice, Insert and Join\n Extract: Used to extract a page or a range of pages from a PDF. Requires a source PDF, a page or range of pages in the format of [first page]-[last page] (e.g., 2-5), and a name for the output PDF.\n Slice: Cuts a PDF into several smaller PDFs, each containing an equal number of pages. For example, if a user wants to cut a 10-page PDF into 5 PDFs of 2 pages each, they could use this function. The function will create 5 PDFs, each containing 2 pages from the source PDF. If there are not enough pages in the source PDF to fill all 5 PDFs with 2 pages each, the remaining pages will be added to the last document.\n Insert: Inserts a PDF into another PDF. Requires a source PDF, the PDF to be inserted, the page after which the inserted PDF will be inserted, and a name for the output PDF.\n Join: Concatenates two or more PDFs together. Requires a name for the output PDF and an indefinite number of PDFs to be joined.\n Command-line arguments (argv1 is the file name):\n Extract: 2=source pdf 3=pages 4=output pdf \n Slice: 2=source pdf 3=pages per pdf 4=output pdf \n Insert: 2=source pdf 3=inserted pdf 4=insertion page 5=output pdf \n Join: 2=output pdf 3...=args(PDF file names to join together")
        elif start != "extract" and start != "slice" and start != "insert" and start != "join" and start != "help":
            print("The chosen option is invalid")
    else:
        if sys.argv[1].lower() == "extract":
            extract(sys.argv[2], sys.argv[3], sys.argv[4]) # 2=source_pdf 3=pages 4=output_pdf
        if sys.argv[1].lower() == "slice":
            slice(sys.argv[2], sys.argv[3], sys.argv[4]) # 2=source_pdf 3=pages_per_pdf 4=output_pdf
        if sys.argv[1].lower() == "insert":
            insert(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]) # 2=source_pdf 3=inserted_pdf 4=insertion_page 5=output_pdf
        if sys.argv[1].lower() == "join":
            args = sys.argv[3:]
            join(sys.argv[2], *args) # 2=output_pdf 3...=args(PDF file names to join together)

def extract(source_pdf, pdf_pages, output_pdf):
    # Verifying that all PDFs end with ".pdf"
    if not source_pdf.endswith(".pdf"):
        source_pdf += ".pdf"
    if not output_pdf.endswith(".pdf"):
        output_pdf += ".pdf"

    # Initializing a reader and writer, and catching invalid documents
    try:
        reader = PdfReader(source_pdf)
    except Exception:
        sys.exit("File could not be opened as PDF")
    writer = PdfWriter()

    # Try-except block to check if the user wants a range of pages or a single page
    try:
        # Splitting the range of pages into two variables, and compensating for the 0 indexation
        start, stop = pdf_pages.split("-")
        start = int(start) - 1
        stop = int(stop)

        # Condition to check if the range goes from lower to higher
        if start + 1 > stop:
            sys.exit("The transaction could not be completed because the range provided goes from higher to lower")

        # Try-except block to check for page numbers exceeding the total amount of pages in the PDF
        try:

        # Opening the named pdf for output, looping over the pages to extract, writing them, and creating a pdf
            with open(output_pdf, "wb") as fp:
                for i in range(start, stop):
                    writer.add_page(reader.pages[i])
                writer.write(fp)

        except IndexError:
            sys.exit("The transaction could not be completed because a page number requested exceeds the number of pages in the PDF")

    except (ValueError, AttributeError):
        try:
        # If the user only wants to extract 1 page and make sure it's < 0
            pdf_pages = int(pdf_pages) - 1
            if pdf_pages < 0:
                sys.exit("Number must be a positive integer")

            # Try-except block to check for a page number exceeding the total amount of pages in the PDF
            try:

                # Opening the named pdf, writing the page to extract, and creating a pdf
                with open(output_pdf, "wb") as fp:
                    writer.add_page(reader.pages[pdf_pages])
                    writer.write(fp)
            except IndexError:
                sys.exit("The transaction could not be completed because the page number requested exceeds the number of pages in the PDF")

        # If the user inputs non-numeric characters, let them know
        except ValueError:
            sys.exit("Number must be a positive integer")


def slice(source_pdf, pages_per_pdf, output_pdf):
    # Verifying that all PDFs end with ".pdf"
    if not source_pdf.endswith(".pdf"):
        source_pdf += ".pdf"

    # Initializing a reader and writer
    try:
        reader = PdfReader(source_pdf)
    except Exception:
        sys.exit("File could not be opened as PDF")
    writer = PdfWriter()

    # Turning the amount of pages per pdf into an integer, and checking that the number is valid
    try:
        pages_per_pdf = int(pages_per_pdf)
    except ValueError:
        sys.exit("The number of pages per PDF must be a positive integer")
    if pages_per_pdf < 1:
        sys.exit("The number of pages per PDF must be a positive integer")

    # Initializing the j variable to 1 in order to
    j = 1

    if output_pdf.endswith(".pdf"):
        output_pdf = output_pdf.replace(".pdf", "")

    # For loop to loop over all pages of the pdf document, and make a pdf per the number of pages
    for i in range(len(reader.pages)):
        writer.add_page(reader.pages[i])
        with open(f"{output_pdf}{j}.pdf", "wb") as fp:

            # Making a pdf every time the number of pages is met or whenever there are no more pages to read
            if len(writer.pages) == pages_per_pdf or i == len(reader.pages) - 1:
                writer.write(fp)

                # Creating a new writer and incrementing the number of the pdf file
                writer = PdfWriter()
                j += 1


def insert(source_pdf, inserted_pdf, insertion_page, output_pdf):
    # Verifying that all PDFs end with ".pdf"
    if not source_pdf.endswith(".pdf"):
        source_pdf += ".pdf"
    if not inserted_pdf.endswith(".pdf"):
        inserted_pdf += ".pdf"
    if not output_pdf.endswith(".pdf"):
        output_pdf += ".pdf"

    # Initializing a merger
    merger = PdfWriter()

    # Turning the insertion page into a integer
    try:
        insertion_page = int(insertion_page)
    except ValueError:
        sys.exit("The insertion page must be a positive integer")
    if insertion_page < 0:
        sys.exit("The insertion page must be a positive integer")

    # Defining variables for both opened documents
    try:
        file1 = open(source_pdf, "rb")
        file2 = open(inserted_pdf, "rb")
    except Exception:
        sys.exit("File(s) could not be opened as PDF")

    # Adding the first file to the merger and inserting the second file at the specified position
    merger.append(fileobj=file1)
    merger.merge(position=(insertion_page), fileobj=file2)

    # Creating a new document (of specified name)
    with open(output_pdf, "wb") as fp:
        merger.write(fp)


def join(output_pdf, *args):
    # Verifying that all the output PDF ends with ".pdf"
    if not output_pdf.endswith(".pdf"):
        output_pdf += ".pdf"

    # Initializing a merger
    merger = PdfWriter()

    # Defining an empty list and looping over all pdf arguments to verify if they actually exist
    pdfs = []
    for pdf in args:
        if not pdf.endswith(".pdf"):
            pdf += ".pdf"
        if os.path.isfile(pdf):
            pdfs.append(pdf)
    if not pdfs:
        sys.exit("No files could be opened as PDFs.")

    # Appending all PDFs together
    for pdf in pdfs:
        merger.append(pdf)

    # Creating the output file and closing the merger
    merger.write(output_pdf)
    merger.close()

if __name__ == "__main__":
    main()

