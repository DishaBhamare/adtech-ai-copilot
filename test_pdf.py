from services.document_processor import extract_text, chunk_text

pdf_path = "data/documents/openrtb_intro.pdf"

content = extract_text(pdf_path)

chunks = chunk_text(content)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}:")
    print(chunk)
    print("----------------")

print("Total chunks:", len(chunks))

long_text = "OpenRTB is used in programmatic advertising. " * 30

test_chunks = chunk_text(long_text)

print("Test total chunks:", len(test_chunks))

for i, chunk in enumerate(test_chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)