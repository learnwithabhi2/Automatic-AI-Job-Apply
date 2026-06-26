import fitz  # PyMuPDF


class ResumeReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def extract_text(self):
        doc = fitz.open(self.file_path)

        text = ""

        for page in doc:
            text += page.get_text()

        doc.close()

        return text


if __name__ == "__main__":
    reader = ResumeReader("data/resume.pdf")

    resume = reader.extract_text()

    print("=" * 80)
    print(resume)