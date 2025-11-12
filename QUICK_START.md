# CV PDF Extraction - Quick Start Guide

## Installation (One-time Setup)

```bash
python3 -m pip install PyMuPDF Pillow numpy --user
```

## Usage Examples

### 1. Single CV Extraction

Extract CV and save to both JSON and Markdown:
```bash
python3 cv_pdf_extractor.py path/to/cv.pdf
```

Output files:
- `cv.json` - Structured data in JSON format
- `cv.md` - Formatted markdown document

### 2. Specify Output Format

JSON only:
```bash
python3 cv_pdf_extractor.py cv.pdf json
```

Markdown only:
```bash
python3 cv_pdf_extractor.py cv.pdf markdown
```

### 3. Batch Processing

Process all CVs in a directory:
```bash
python3 batch_cv_extractor.py ./cv_folder
```

With custom output directory:
```bash
python3 batch_cv_extractor.py ./cv_folder ./output_folder
```

With more parallel workers (faster):
```bash
python3 batch_cv_extractor.py ./cv_folder ./output_folder 8
```

### 4. Create Test CV

Generate a sample CV for testing:
```bash
python3 create_sample_cv.py
python3 cv_pdf_extractor.py sample_cv.pdf
```

## What Gets Extracted?

The extractor automatically identifies and extracts:

- **Personal Info**: Name, email, phone, address, marital status
- **Profile**: Professional summary and career objectives
- **Education**: Degrees, institutions, years
- **Experience**: Positions, companies, dates, responsibilities
- **Skills**: Technical, software, and other skills
- **Languages**: Language proficiency levels
- **Interests**: Hobbies and areas of interest

## Output Formats

### JSON Structure
```json
{
  "personal_info": { "email": "...", "phone": "..." },
  "profile": "Career summary...",
  "education": [{ "year": "2023", "degree_type": "Bachelor", ... }],
  "experience": [{ "period": "2022-2023", "position": "...", ... }],
  "skills": { "technical": [...], "software": [...], "other": [...] },
  "languages": [{ "language": "English", "level": "fluent" }],
  "interests": "...",
  "raw_text": "Complete extracted text..."
}
```

### Markdown Format
Clean, formatted document with sections:
- Personal Information
- Profile
- Education
- Professional Experience
- Skills
- Languages
- Interests

## Python API Usage

```python
from cv_pdf_extractor import CVPDFExtractor

# Initialize extractor
extractor = CVPDFExtractor("path/to/cv.pdf")

# Extract text
text = extractor.extract_with_layout()

# Parse CV structure
cv_data = extractor.parse_cv_structure()

# Access data
print("Email:", cv_data["personal_info"].get("email"))
print("Education:", len(cv_data["education"]), "entries")
print("Experience:", len(cv_data["experience"]), "entries")

# Save outputs
extractor.save_to_json("output.json")
extractor.save_to_markdown("output.md")
```

## Batch Processing API

```python
from batch_cv_extractor import BatchCVExtractor

# Initialize batch processor
batch = BatchCVExtractor(
    input_dir="./cvs",
    output_dir="./output",
    max_workers=4
)

# Process all CVs
results = batch.process_batch(parallel=True)

# Print summary
batch.print_summary()

# Save summary report
batch.save_summary_report()
```

## Supported Languages

- **French**: Formation, Expérience, Compétences, Langues
- **English**: Education, Experience, Skills, Languages

Both languages are automatically recognized.

## Troubleshooting

### No text extracted (0 characters)
**Problem**: PDF contains only images, no embedded text

**Solution**:
- Verify PDF has text: `python3 -c "import fitz; print(fitz.open('cv.pdf')[0].get_text())"`
- For image-based PDFs, use the full DeepSeek-OCR model with GPU

### Missing information
**Problem**: Some fields not detected

**Solution**:
- Check `raw_text` field in JSON output
- Adjust extraction patterns in `cv_pdf_extractor.py`
- Ensure CV follows standard formatting

### Wrong section detection
**Problem**: Sections incorrectly identified

**Solution**:
- Verify section headers in your CV
- Add custom keywords to section detection
- Check CV uses clear section headers

## File Locations

- **Main extractor**: `cv_pdf_extractor.py`
- **Batch processor**: `batch_cv_extractor.py`
- **Sample CV creator**: `create_sample_cv.py`
- **Full documentation**: `CV_EXTRACTION_README.md`
- **Project README**: `README.md`

## Performance

- **Single CV (1-2 pages)**: < 1 second
- **Large CV (5+ pages)**: 2-3 seconds
- **Batch processing**: Parallel with configurable workers

## Next Steps

1. Test with sample CV: `python3 create_sample_cv.py && python3 cv_pdf_extractor.py sample_cv.pdf`
2. Try with your own CV: `python3 cv_pdf_extractor.py your_cv.pdf`
3. Batch process multiple CVs: `python3 batch_cv_extractor.py ./cv_directory`
4. Read full documentation: `CV_EXTRACTION_README.md`

## Support

For issues or questions:
1. Check the full documentation in `CV_EXTRACTION_README.md`
2. Review source code comments
3. Test with the sample CV
4. Check main project README for DeepSeek-OCR details
