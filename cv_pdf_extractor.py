#!/usr/bin/env python3
"""
CV PDF OCR Extraction Script
Extracts text content from CV/Resume PDFs and structures the information.
Works without requiring GPU or the full DeepSeek-OCR model for basic text extraction.
"""

import fitz  # PyMuPDF
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import sys


class CVPDFExtractor:
    """Extracts and structures CV information from PDF documents."""

    def __init__(self, pdf_path: str):
        """
        Initialize the CV PDF extractor.

        Args:
            pdf_path: Path to the PDF file
        """
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")

        self.doc = fitz.open(str(self.pdf_path))
        self.raw_text = ""
        self.structured_data = {}

    def extract_text(self, dpi: int = 144) -> str:
        """
        Extract text from all pages of the PDF.

        Args:
            dpi: Resolution for text extraction

        Returns:
            Extracted text content
        """
        text_parts = []

        for page_num in range(len(self.doc)):
            page = self.doc[page_num]

            # Extract text with layout preservation
            text = page.get_text("text")

            if text.strip():
                text_parts.append(f"--- Page {page_num + 1} ---\n{text}")

        self.raw_text = "\n\n".join(text_parts)
        return self.raw_text

    def extract_with_layout(self) -> str:
        """
        Extract text with better layout preservation using blocks.

        Returns:
            Extracted text with layout information
        """
        text_parts = []

        for page_num in range(len(self.doc)):
            page = self.doc[page_num]

            # Extract text blocks (preserves layout better)
            blocks = page.get_text("blocks")

            page_text = []
            for block in blocks:
                # block format: (x0, y0, x1, y1, text, block_no, block_type)
                if len(block) >= 5:
                    block_text = block[4].strip()
                    if block_text:
                        page_text.append(block_text)

            if page_text:
                text_parts.append(f"--- Page {page_num + 1} ---\n" + "\n".join(page_text))

        self.raw_text = "\n\n".join(text_parts)
        return self.raw_text

    def parse_cv_structure(self) -> Dict:
        """
        Parse the extracted text to identify CV structure and sections.

        Returns:
            Dictionary containing structured CV information
        """
        if not self.raw_text:
            self.extract_with_layout()

        # Initialize structure
        cv_data = {
            "personal_info": {},
            "profile": "",
            "education": [],
            "experience": [],
            "skills": {},
            "languages": [],
            "interests": "",
            "raw_text": self.raw_text
        }

        # Extract personal information
        cv_data["personal_info"] = self._extract_personal_info()

        # Extract sections
        sections = self._identify_sections()

        # Parse each section
        for section_name, section_text in sections.items():
            if any(keyword in section_name.lower() for keyword in ["profil", "profile", "objectif", "objective"]):
                cv_data["profile"] = section_text.strip()

            elif any(keyword in section_name.lower() for keyword in ["formation", "education", "étude", "diplôme"]):
                cv_data["education"] = self._parse_education(section_text)

            elif any(keyword in section_name.lower() for keyword in ["expérience", "experience", "professionnel"]):
                cv_data["experience"] = self._parse_experience(section_text)

            elif any(keyword in section_name.lower() for keyword in ["compétence", "competence", "skills"]):
                cv_data["skills"] = self._parse_skills(section_text)

            elif any(keyword in section_name.lower() for keyword in ["langue", "language"]):
                cv_data["languages"] = self._parse_languages(section_text)

            elif any(keyword in section_name.lower() for keyword in ["intérêt", "interest", "loisir", "hobbies"]):
                cv_data["interests"] = section_text.strip()

        self.structured_data = cv_data
        return cv_data

    def _extract_personal_info(self) -> Dict:
        """Extract personal information like name, email, phone, address."""
        info = {}

        # Extract email
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, self.raw_text)
        if emails:
            info["email"] = emails[0]

        # Extract phone numbers (various formats)
        phone_patterns = [
            r'\+?\d{1,4}[\s-]?\(?\d{1,4}\)?[\s-]?\d{1,4}[\s-]?\d{1,4}[\s-]?\d{1,9}',
            r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b'
        ]
        for pattern in phone_patterns:
            phones = re.findall(pattern, self.raw_text)
            if phones:
                info["phone"] = phones[0].strip()
                break

        # Try to extract name (usually first non-empty line or near "Nom"/"Name")
        lines = [line.strip() for line in self.raw_text.split('\n') if line.strip()]
        for i, line in enumerate(lines[:20]):  # Check first 20 lines
            if re.match(r'^(Nom|Name)\s*[:：]?\s*(.+)', line, re.IGNORECASE):
                match = re.match(r'^(Nom|Name)\s*[:：]?\s*(.+)', line, re.IGNORECASE)
                info["last_name"] = match.group(2).strip()
            elif re.match(r'^(Prénom|Prenom|First\s*Name)\s*[:：]?\s*(.+)', line, re.IGNORECASE):
                match = re.match(r'^(Prénom|Prenom|First\s*Name)\s*[:：]?\s*(.+)', line, re.IGNORECASE)
                info["first_name"] = match.group(2).strip()
            elif re.match(r'^(Adresse|Address)\s*[:：]?\s*(.+)', line, re.IGNORECASE):
                match = re.match(r'^(Adresse|Address)\s*[:：]?\s*(.+)', line, re.IGNORECASE)
                info["address"] = match.group(2).strip()
            elif "statut" in line.lower() or "marital" in line.lower():
                info["marital_status"] = line.split(':')[-1].strip() if ':' in line else ""

        return info

    def _identify_sections(self) -> Dict[str, str]:
        """Identify different sections in the CV."""
        sections = {}

        # Common section headers in French and English
        section_patterns = [
            r'(?:^|\n)([A-ZÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝ][A-Za-zÀ-ÿ\s]+?)\s*[:：]\s*(?=\n)',
            r'(?:^|\n)([A-ZÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝ][A-Za-zÀ-ÿ\s]+?)(?=\n+[·•\-\d])',
        ]

        lines = self.raw_text.split('\n')
        current_section = "Header"
        current_content = []

        for line in lines:
            line_stripped = line.strip()

            # Check if line is a potential section header
            is_header = False
            if line_stripped and len(line_stripped) < 50:
                # Check if it's all caps or title case and followed by content
                if (line_stripped.isupper() or
                    (line_stripped[0].isupper() and
                     any(keyword in line_stripped.lower() for keyword in
                         ["profil", "formation", "expérience", "compétence",
                          "langue", "intérêt", "profile", "education",
                          "experience", "skills", "language", "interest"]))):
                    is_header = True

            if is_header:
                # Save previous section
                if current_content:
                    sections[current_section] = '\n'.join(current_content)

                current_section = line_stripped.rstrip(':：')
                current_content = []
            else:
                current_content.append(line)

        # Save last section
        if current_content:
            sections[current_section] = '\n'.join(current_content)

        return sections

    def _parse_education(self, text: str) -> List[Dict]:
        """Parse education section."""
        education = []

        # Split by year patterns or bullet points
        entries = re.split(r'\n(?=\d{4}|[·•\-])', text)

        for entry in entries:
            entry = entry.strip()
            if not entry or len(entry) < 10:
                continue

            edu_item = {}

            # Extract year
            year_match = re.search(r'\b(19|20)\d{2}\b', entry)
            if year_match:
                edu_item["year"] = year_match.group(0)

            # Extract degree keywords
            degree_keywords = ["licence", "master", "doctorat", "deug", "baccalauréat",
                             "bachelor", "phd", "diploma", "degree"]
            for keyword in degree_keywords:
                if keyword in entry.lower():
                    edu_item["degree_type"] = keyword.title()
                    break

            edu_item["description"] = entry
            education.append(edu_item)

        return education

    def _parse_experience(self, text: str) -> List[Dict]:
        """Parse professional experience section."""
        experiences = []

        # Split by year patterns or bullet points
        entries = re.split(r'\n(?=\d{4}|[·•\-])', text)

        for entry in entries:
            entry = entry.strip()
            if not entry or len(entry) < 10:
                continue

            exp_item = {}

            # Extract year/date range
            date_match = re.search(r'\b(19|20)\d{2}(?:\s*-\s*(?:(19|20)\d{2}|présent|present|actuel))?\b', entry)
            if date_match:
                exp_item["period"] = date_match.group(0)

            # Extract company/organization
            lines = entry.split('\n')
            if len(lines) > 1:
                exp_item["position"] = lines[0].strip('·•- ')
                if len(lines) > 2:
                    exp_item["company"] = lines[1].strip()

            exp_item["description"] = entry
            experiences.append(exp_item)

        return experiences

    def _parse_skills(self, text: str) -> Dict:
        """Parse skills section."""
        skills = {
            "technical": [],
            "software": [],
            "other": []
        }

        lines = [line.strip() for line in text.split('\n') if line.strip()]

        for line in lines:
            line_clean = line.strip('·•- ')

            if any(keyword in line.lower() for keyword in ["informatique", "computer", "software", "logiciel"]):
                # Extract software/tools mentioned
                tools = re.split(r'[,;:]', line_clean)
                skills["software"].extend([t.strip() for t in tools if t.strip() and len(t.strip()) > 2])
            elif any(keyword in line.lower() for keyword in ["technique", "technical"]):
                skills["technical"].append(line_clean)
            else:
                skills["other"].append(line_clean)

        return skills

    def _parse_languages(self, text: str) -> List[Dict]:
        """Parse languages section."""
        languages = []

        # Common language proficiency levels
        proficiency_keywords = {
            "native": ["maternelle", "native", "langue maternelle"],
            "fluent": ["courant", "fluent", "fluide"],
            "intermediate": ["intermédiaire", "intermediate", "moyen"],
            "basic": ["base", "basic", "élémentaire", "notions"]
        }

        lines = [line.strip() for line in text.split('\n') if line.strip()]

        for line in lines:
            line_clean = line.strip('·•- ')

            lang_item = {"language": "", "level": ""}

            # Try to split by colon or parentheses
            if ':' in line_clean:
                parts = line_clean.split(':', 1)
                lang_item["language"] = parts[0].strip()
                lang_item["level"] = parts[1].strip()
            elif '(' in line_clean:
                match = re.match(r'([^(]+)\s*\(([^)]+)\)', line_clean)
                if match:
                    lang_item["language"] = match.group(1).strip()
                    lang_item["level"] = match.group(2).strip()
            else:
                lang_item["language"] = line_clean

            # Normalize proficiency level
            for level, keywords in proficiency_keywords.items():
                if any(kw in lang_item["level"].lower() for kw in keywords):
                    lang_item["level"] = level
                    break

            if lang_item["language"]:
                languages.append(lang_item)

        return languages

    def save_to_json(self, output_path: Optional[str] = None) -> str:
        """
        Save structured CV data to JSON file.

        Args:
            output_path: Path to save JSON file. If None, uses PDF name.

        Returns:
            Path to saved JSON file
        """
        if not self.structured_data:
            self.parse_cv_structure()

        if output_path is None:
            output_path = self.pdf_path.with_suffix('.json')

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.structured_data, f, ensure_ascii=False, indent=2)

        return str(output_path)

    def save_to_markdown(self, output_path: Optional[str] = None) -> str:
        """
        Save structured CV data to Markdown file.

        Args:
            output_path: Path to save Markdown file. If None, uses PDF name.

        Returns:
            Path to saved Markdown file
        """
        if not self.structured_data:
            self.parse_cv_structure()

        if output_path is None:
            output_path = self.pdf_path.with_suffix('.md')

        md_content = self._generate_markdown()

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)

        return str(output_path)

    def _generate_markdown(self) -> str:
        """Generate Markdown representation of CV data."""
        data = self.structured_data
        lines = ["# CV / Resume\n"]

        # Personal Information
        if data.get("personal_info"):
            lines.append("## Personal Information\n")
            for key, value in data["personal_info"].items():
                lines.append(f"- **{key.replace('_', ' ').title()}**: {value}")
            lines.append("")

        # Profile
        if data.get("profile"):
            lines.append("## Profile\n")
            lines.append(data["profile"])
            lines.append("")

        # Education
        if data.get("education"):
            lines.append("## Education\n")
            for edu in data["education"]:
                if "year" in edu:
                    lines.append(f"### {edu.get('year')} - {edu.get('degree_type', 'Degree')}")
                lines.append(edu.get("description", ""))
                lines.append("")

        # Experience
        if data.get("experience"):
            lines.append("## Professional Experience\n")
            for exp in data["experience"]:
                if "period" in exp:
                    lines.append(f"### {exp.get('period')}")
                if "position" in exp:
                    lines.append(f"**{exp.get('position')}**")
                if "company" in exp:
                    lines.append(f"*{exp.get('company')}*")
                lines.append(exp.get("description", ""))
                lines.append("")

        # Skills
        if data.get("skills"):
            lines.append("## Skills\n")
            skills = data["skills"]
            if skills.get("technical"):
                lines.append("### Technical Skills")
                for skill in skills["technical"]:
                    lines.append(f"- {skill}")
                lines.append("")
            if skills.get("software"):
                lines.append("### Software & Tools")
                for skill in skills["software"]:
                    lines.append(f"- {skill}")
                lines.append("")
            if skills.get("other"):
                lines.append("### Other Skills")
                for skill in skills["other"]:
                    lines.append(f"- {skill}")
                lines.append("")

        # Languages
        if data.get("languages"):
            lines.append("## Languages\n")
            for lang in data["languages"]:
                lines.append(f"- **{lang.get('language')}**: {lang.get('level', 'N/A')}")
            lines.append("")

        # Interests
        if data.get("interests"):
            lines.append("## Interests\n")
            lines.append(data["interests"])
            lines.append("")

        return "\n".join(lines)

    def __del__(self):
        """Close the PDF document."""
        if hasattr(self, 'doc'):
            self.doc.close()


def main():
    """Main entry point for command-line usage."""
    if len(sys.argv) < 2:
        print("Usage: python cv_pdf_extractor.py <pdf_file_path> [output_format]")
        print("  output_format: json, markdown, or both (default: both)")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_format = sys.argv[2] if len(sys.argv) > 2 else "both"

    try:
        print(f"Processing CV PDF: {pdf_path}")

        # Create extractor
        extractor = CVPDFExtractor(pdf_path)

        # Extract text
        print("Extracting text from PDF...")
        text = extractor.extract_with_layout()
        print(f"Extracted {len(text)} characters")

        # Parse structure
        print("Parsing CV structure...")
        cv_data = extractor.parse_cv_structure()

        # Save outputs
        if output_format in ["json", "both"]:
            json_path = extractor.save_to_json()
            print(f"Saved JSON to: {json_path}")

        if output_format in ["markdown", "both"]:
            md_path = extractor.save_to_markdown()
            print(f"Saved Markdown to: {md_path}")

        # Print summary
        print("\n=== CV Summary ===")
        if cv_data.get("personal_info"):
            print("\nPersonal Info:")
            for key, value in cv_data["personal_info"].items():
                print(f"  {key}: {value}")

        if cv_data.get("education"):
            print(f"\nEducation entries: {len(cv_data['education'])}")

        if cv_data.get("experience"):
            print(f"Experience entries: {len(cv_data['experience'])}")

        if cv_data.get("languages"):
            print(f"Languages: {len(cv_data['languages'])}")

        print("\nProcessing complete!")

    except Exception as e:
        print(f"Error processing CV: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
