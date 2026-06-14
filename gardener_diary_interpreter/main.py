import argparse
from gardener_diary_interpreter.core import DiaryInterpreter
from gardener_diary_interpreter.utils import load_entries, save_analysis

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Algorithmic Gardener's Diary Interpreter.")
    parser.add_argument("input_file", help="Path to the JSON file containing diary entries.")
    parser.add_argument("-o", "--output_file", help="Path to save the analysis results (JSON).", default="analysis_results.json")
    args = parser.parse_args()

    interpreter = DiaryInterpreter()
    entries = load_entries(args.input_file)

    if not entries:
        print("No entries loaded. Exiting.")
        return

    all_analysis = []
    print(f"Analyzing {len(entries)} diary entries...")
    for i, entry_data in enumerate(entries):
        entry_text = entry_data.get("entry", "")
        entry_date = entry_data.get("date", f"Entry {i+1}")
        
        if not entry_text:
            print(f"Skipping entry {entry_date} due to missing text.")
            continue

        print(f"Processing: {entry_date}")
        analysis = interpreter.analyze_entry(entry_text)
        suggestion = interpreter.suggest_treatment(analysis)
        
        all_analysis.append({
            "entry_date": entry_date,
            "original_entry": entry_text,
            "analysis": analysis,
            "treatment_suggestion": suggestion
        })

    save_analysis(args.output_file, all_analysis)
    print(f"Analysis complete. Results saved to {args.output_file}")

if __name__ == "__main__":
    main()
