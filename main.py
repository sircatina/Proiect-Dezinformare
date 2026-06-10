from core.pipeline import FactCheckPipeline


def read_multiline_input() -> str:
    print("Introdu textul. La final scrie o linie separată care conține doar END")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def main():
    print("Alege tipul de input:")
    print("1 - text")
    print("2 - url")
    print("3 - article")

    choice = input("Opțiune: ").strip()

    mapping = {
        "1": "text",
        "2": "url",
        "3": "article",
    }

    input_type = mapping.get(choice)
    if not input_type:
        print("Opțiune invalidă.")
        return

    if input_type == "url":
        raw_input_data = input("Introdu URL-ul:\n").strip()
    elif input_type == "text":
        raw_input_data = input("Introdu textul scurt:\n").strip()
    else:
        raw_input_data = read_multiline_input()

    pipeline = FactCheckPipeline(max_sources_to_analyze=5)

    try:
        output_file = pipeline.run(
            input_type=input_type,
            raw_input=raw_input_data,
            output_path="verdict_output.txt",
        )
        print(f"Analiza a fost salvată în: {output_file}")
    except Exception as exc:
        print(f"A apărut o eroare: {exc}")


if __name__ == "__main__":
    main()