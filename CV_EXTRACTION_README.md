# CV PDF OCR Extraction

This feature provides automated extraction and structuring of CV/Resume information from PDF documents.

## Overview

The CV PDF OCR extraction system can:
- Extract text content from PDF CVs with layout preservation
- Parse and structure CV information into organized sections
- Export structured data to JSON and Markdown formats
- Handle CVs in multiple languages (French, English, etc.)

## Features

### Automated Information Extraction

The system automatically identifies and extracts:

- **Personal Information**: Name, email, phone, address, marital status
- **Professional Profile**: Career summary and objectives
- **Education**: Degrees, institutions, years, and descriptions
- **Professional Experience**: Positions, companies, dates, and responsibilities
- **Skills**: Technical skills, software proficiency, and other competencies
- **Languages**: Language proficiency levels
- **Interests**: Hobbies and areas of interest

### Output Formats

- **JSON**: Structured data for programmatic processing
- **Markdown**: Human-readable formatted output
- **Raw Text**: Complete extracted text with layout information

## Installation

### Requirements

```bash
python3 -m pip install PyMuPDF Pillow numpy --user
```

### Dependencies

- **PyMuPDF (fitz)**: PDF processing and text extraction
- **Pillow**: Image processing support
- **numpy**: Numerical operations

## Usage

### Basic Usage

```bash
python3 cv_pdf_extractor.py <pdf_file_path> [output_format]
```

**Parameters:**
- `pdf_file_path`: Path to the CV PDF file (required)
- `output_format`: Output format - `json`, `markdown`, or `both` (default: `both`)

### Examples

#### Extract CV and save to both JSON and Markdown:
```bash
python3 cv_pdf_extractor.py sample_cv.pdf
```

#### Extract and save only to JSON:
```bash
python3 cv_pdf_extractor.py my_resume.pdf json
```

#### Extract and save only to Markdown:
```bash
python3 cv_pdf_extractor.py candidate_cv.pdf markdown
```

### Programmatic Usage

```python
from cv_pdf_extractor import CVPDFExtractor

# Create extractor instance
extractor = CVPDFExtractor("path/to/cv.pdf")

# Extract text with layout preservation
text = extractor.extract_with_layout()

# Parse CV structure
cv_data = extractor.parse_cv_structure()

# Access structured data
print("Name:", cv_data["personal_info"].get("first_name"))
print("Email:", cv_data["personal_info"].get("email"))
print("Education entries:", len(cv_data["education"]))
print("Experience entries:", len(cv_data["experience"]))

# Save outputs
json_path = extractor.save_to_json("output.json")
md_path = extractor.save_to_markdown("output.md")
```

## Output Structure

### JSON Output Format

```json
{
  "personal_info": {
    "email": "email@example.com",
    "phone": "+1234567890",
    "first_name": "John",
    "last_name": "Doe",
    "address": "City, Country",
    "marital_status": "Single"
  },
  "profile": "Professional summary and career objectives...",
  "education": [
    {
      "year": "2023",
      "degree_type": "Bachelor",
      "description": "Bachelor in Computer Science - University Name"
    }
  ],
  "experience": [
    {
      "period": "2022-2023",
      "position": "Software Engineer",
      "company": "Company Name",
      "description": "Responsibilities and achievements..."
    }
  ],
  "skills": {
    "technical": ["Skill 1", "Skill 2"],
    "software": ["Tool 1", "Tool 2"],
    "other": ["Other skills"]
  },
  "languages": [
    {
      "language": "English",
      "level": "fluent"
    }
  ],
  "interests": "Areas of interest...",
  "raw_text": "Complete extracted text..."
}
```

### Markdown Output Format

The Markdown output provides a formatted, human-readable CV with sections:

```markdown
# CV / Resume

## Personal Information
- **Email**: email@example.com
- **Phone**: +1234567890

## Profile
Professional summary...

## Education
### 2023 - Bachelor
Description...

## Professional Experience
### 2022-2023
**Position** - Company
Responsibilities...

## Skills
### Technical Skills
- Skill 1

## Languages
- **English**: fluent

## Interests
Hobbies and interests...
```

## Supported Languages

The extractor supports CVs in multiple languages with automatic section detection:

- **French**: Formation, Expérience Professionnelle, Compétences, Langues, etc.
- **English**: Education, Professional Experience, Skills, Languages, etc.

Section keywords are automatically recognized in both languages.

## Features & Capabilities

### Text Extraction Methods

1. **Standard Text Extraction**: Fast extraction with basic layout preservation
2. **Block-Based Extraction**: Better layout preservation using text blocks
3. **Coordinate-Based**: Maintains spatial relationships between text elements

### Parsing Intelligence

- **Smart Section Detection**: Automatically identifies CV sections using multiple heuristics
- **Multi-Format Date Recognition**: Handles various date formats (YYYY, YYYY-YYYY, ranges)
- **Contact Information Extraction**: Robust pattern matching for emails and phone numbers
- **Language Detection**: Identifies language proficiency levels in multiple languages

### Error Handling

- Validates PDF file existence
- Gracefully handles malformed PDFs
- Continues processing even if some sections cannot be parsed
- Provides detailed error messages and stack traces

## Limitations

### Current Limitations

1. **Layout Complexity**: Very complex layouts with multiple columns may require adjustment
2. **Image-Based PDFs**: If the PDF contains only images (scanned documents) without embedded text, basic extraction won't work
3. **Language Support**: Optimized for French and English; other languages may require customization
4. **Name Extraction**: Name detection relies on specific patterns; unconventional formats may not be detected

### For Image-Based PDFs (Future Enhancement)

For scanned CVs or image-based PDFs, you can use the full DeepSeek-OCR model:

```bash
cd DeepSeek-OCR-master/DeepSeek-OCR-vllm/
python run_dpsk_ocr_pdf.py --input_path /path/to/cv.pdf
```

This requires:
- GPU with sufficient memory (recommended: A100-40G)
- Full dependencies from `requirements.txt`
- DeepSeek-OCR model weights

## Testing

### Create Sample CV for Testing

```bash
python3 create_sample_cv.py
```

This creates a `sample_cv.pdf` with test data.

### Run Tests

```bash
# Test with sample CV
python3 cv_pdf_extractor.py sample_cv.pdf both

# Verify outputs
cat sample_cv.json
cat sample_cv.md
```

## Example Output

Given the sample CV for Youness HARAKAT, the extractor produces:

**Extracted Information:**
- Email: harakaty56@gmail.com
- Phone: +212 773-623938
- Education: 3 entries (Licence, DEUG, Baccalauréat)
- Experience: 4 entries (LEONI, La Maison du Cérame)
- Skills: Informatique, Langues, Techniques
- Languages: Arabe, Français, Anglais

## Advanced Usage

### Custom Section Detection

You can modify `_identify_sections()` in `cv_pdf_extractor.py` to add custom section headers:

```python
section_keywords = [
    "your_custom_section",
    "autre_section"
]
```

### Custom Parsing Logic

Extend the parsing methods to handle specific CV formats:

```python
def _parse_custom_section(self, text: str) -> List[Dict]:
    # Your custom parsing logic
    pass
```

## Integration with DeepSeek-OCR

This lightweight extractor is designed for text-based PDFs. For advanced OCR with:
- Scanned documents
- Complex layouts
- Image extraction
- Table recognition
- Mathematical formulas

Use the full DeepSeek-OCR implementation in `DeepSeek-OCR-master/DeepSeek-OCR-vllm/`.

## Troubleshooting

### No Text Extracted (0 characters)

**Cause**: PDF contains images only, no embedded text

**Solutions**:
1. Verify PDF has embedded text: `python3 -c "import fitz; doc = fitz.open('file.pdf'); print(doc[0].get_text())"`
2. Use DeepSeek-OCR for image-based PDFs
3. Recreate PDF with embedded text

### Incorrect Section Detection

**Cause**: Non-standard section headers

**Solutions**:
1. Check raw_text in JSON output to see actual section names
2. Add custom keywords to `_identify_sections()`
3. Manually adjust section patterns

### Missing Personal Information

**Cause**: Information format doesn't match regex patterns

**Solutions**:
1. Review `_extract_personal_info()` patterns
2. Add custom patterns for your CV format
3. Check raw_text to see actual format

## Performance

- **Small CVs (1-2 pages)**: < 1 second
- **Large CVs (5+ pages)**: 2-3 seconds
- **Batch Processing**: Process multiple CVs in parallel using multiprocessing

## License

This feature is part of the DeepSeek-OCR project. Refer to the main LICENSE file for details.

## Contributing

Contributions are welcome! Areas for improvement:
- Additional language support
- Better name extraction algorithms
- Enhanced section detection
- Multi-column layout support
- Custom CV template support

## Support

For issues or questions:
1. Check this documentation
2. Review the source code comments
3. Test with the sample CV
4. Check the main DeepSeek-OCR documentation

## Version History

- **v1.0.0** (2025-11-12): Initial release
  - Basic text extraction from PDF
  - Structured CV parsing
  - JSON and Markdown output
  - French and English support
