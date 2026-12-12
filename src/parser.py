import pymupdf


if __name__ == "__main__":
    pdf_path = (
        "data/raw/CUAD_v1/full_contract_pdf/Part_II/Distributor/"
        "NETGEAR,INC_04_21_2003-EX-10.16-DISTRIBUTOR AGREEMENT.pdf"
    )

    with pymupdf.open(pdf_path) as document:
        for page in document:
            print(f"Page {page.number + 1}")
            print(page.get_text())