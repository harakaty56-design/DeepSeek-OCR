#!/usr/bin/env python3
"""
Batch CV PDF Extraction Script
Processes multiple CV PDFs in a directory and extracts structured information.
"""

import os
import sys
import json
from pathlib import Path
from typing import List, Dict
from concurrent.futures import ThreadPoolExecutor, as_completed
from cv_pdf_extractor import CVPDFExtractor


class BatchCVExtractor:
    """Batch process multiple CV PDFs."""

    def __init__(self, input_dir: str, output_dir: str = None, max_workers: int = 4):
        """
        Initialize batch extractor.

        Args:
            input_dir: Directory containing CV PDFs
            output_dir: Directory for output files (default: input_dir/extracted)
            max_workers: Maximum number of parallel workers
        """
        self.input_dir = Path(input_dir)
        if not self.input_dir.exists():
            raise FileNotFoundError(f"Input directory not found: {input_dir}")

        if output_dir is None:
            self.output_dir = self.input_dir / "extracted"
        else:
            self.output_dir = Path(output_dir)

        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.max_workers = max_workers
        self.results = []

    def find_pdf_files(self) -> List[Path]:
        """
        Find all PDF files in the input directory.

        Returns:
            List of PDF file paths
        """
        pdf_files = list(self.input_dir.glob("*.pdf"))
        print(f"Found {len(pdf_files)} PDF files in {self.input_dir}")
        return pdf_files

    def process_single_cv(self, pdf_path: Path) -> Dict:
        """
        Process a single CV PDF.

        Args:
            pdf_path: Path to PDF file

        Returns:
            Processing result dictionary
        """
        result = {
            "file": str(pdf_path.name),
            "status": "success",
            "data": None,
            "error": None
        }

        try:
            print(f"Processing: {pdf_path.name}...")

            # Create extractor
            extractor = CVPDFExtractor(str(pdf_path))

            # Extract and parse
            extractor.extract_with_layout()
            cv_data = extractor.parse_cv_structure()

            # Generate output paths
            output_name = pdf_path.stem
            json_path = self.output_dir / f"{output_name}.json"
            md_path = self.output_dir / f"{output_name}.md"

            # Save outputs
            extractor.save_to_json(str(json_path))
            extractor.save_to_markdown(str(md_path))

            result["data"] = {
                "json_file": str(json_path),
                "markdown_file": str(md_path),
                "personal_info": cv_data.get("personal_info", {}),
                "education_count": len(cv_data.get("education", [])),
                "experience_count": len(cv_data.get("experience", [])),
                "languages_count": len(cv_data.get("languages", []))
            }

            print(f"  ✓ {pdf_path.name} - Success")

        except Exception as e:
            result["status"] = "error"
            result["error"] = str(e)
            print(f"  ✗ {pdf_path.name} - Error: {e}")

        return result

    def process_batch(self, parallel: bool = True) -> List[Dict]:
        """
        Process all CV PDFs in batch.

        Args:
            parallel: Use parallel processing (default: True)

        Returns:
            List of processing results
        """
        pdf_files = self.find_pdf_files()

        if not pdf_files:
            print("No PDF files found to process.")
            return []

        print(f"\nProcessing {len(pdf_files)} CVs...")
        print(f"Output directory: {self.output_dir}")
        print(f"Parallel processing: {parallel} (workers: {self.max_workers})\n")

        if parallel:
            # Parallel processing
            with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                futures = {
                    executor.submit(self.process_single_cv, pdf): pdf
                    for pdf in pdf_files
                }

                for future in as_completed(futures):
                    result = future.result()
                    self.results.append(result)
        else:
            # Sequential processing
            for pdf in pdf_files:
                result = self.process_single_cv(pdf)
                self.results.append(result)

        return self.results

    def generate_summary_report(self) -> Dict:
        """
        Generate a summary report of batch processing.

        Returns:
            Summary statistics dictionary
        """
        summary = {
            "total_files": len(self.results),
            "successful": sum(1 for r in self.results if r["status"] == "success"),
            "failed": sum(1 for r in self.results if r["status"] == "error"),
            "results": self.results
        }

        return summary

    def save_summary_report(self, output_path: str = None):
        """
        Save summary report to JSON file.

        Args:
            output_path: Path for summary report (default: output_dir/summary.json)
        """
        if output_path is None:
            output_path = self.output_dir / "batch_summary.json"

        summary = self.generate_summary_report()

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

        print(f"\nSummary report saved: {output_path}")
        return output_path

    def print_summary(self):
        """Print summary statistics to console."""
        summary = self.generate_summary_report()

        print("\n" + "=" * 50)
        print("BATCH PROCESSING SUMMARY")
        print("=" * 50)
        print(f"Total files processed: {summary['total_files']}")
        print(f"Successful: {summary['successful']}")
        print(f"Failed: {summary['failed']}")
        print("=" * 50)

        if summary['failed'] > 0:
            print("\nFailed files:")
            for result in self.results:
                if result['status'] == 'error':
                    print(f"  - {result['file']}: {result['error']}")

        print(f"\nOutput directory: {self.output_dir}")
        print("=" * 50 + "\n")


def main():
    """Main entry point for command-line usage."""
    if len(sys.argv) < 2:
        print("Usage: python batch_cv_extractor.py <input_directory> [output_directory] [max_workers]")
        print("\nArguments:")
        print("  input_directory  : Directory containing CV PDF files (required)")
        print("  output_directory : Directory for output files (optional, default: input_dir/extracted)")
        print("  max_workers      : Maximum parallel workers (optional, default: 4)")
        print("\nExample:")
        print("  python batch_cv_extractor.py ./cvs")
        print("  python batch_cv_extractor.py ./cvs ./output 8")
        sys.exit(1)

    input_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    max_workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4

    try:
        # Create batch extractor
        batch_extractor = BatchCVExtractor(
            input_dir=input_dir,
            output_dir=output_dir,
            max_workers=max_workers
        )

        # Process all CVs
        batch_extractor.process_batch(parallel=True)

        # Print summary
        batch_extractor.print_summary()

        # Save summary report
        batch_extractor.save_summary_report()

        print("Batch processing complete!")

    except Exception as e:
        print(f"Error during batch processing: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
