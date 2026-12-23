# DesignExpertSystem
### Expert System for Graphic Design Guidance & Quality Evaluation

A rule-based expert system developed with Python to support graphic designers through two complementary functions: evaluating existing graphic designs and providing design recommendations before starting a new project.

The system uses a knowledge base of design principles, an inference mechanism, and working memory to analyze design-related information and generate recommendations through an interactive Streamlit interface.

---

## Project Overview

DesignExpertSystem provides two main paths:

### 1. Design Quality Evaluation

This path evaluates an existing graphic design image.

**Workflow:**
1. The user uploads a design image in JPG, JPEG, or PNG format.
2. The image analysis modules extract measurable visual features.
3. The extracted features are stored in working memory.
4. The inference engine applies the design evaluation rules.
5. The system generates a final score out of 100, a quality category, and explanatory feedback.

**Analyzed features include:**
- Contrast level.
- Color harmony score.
- Number of unique colors.
- Visual composition balance.
- White space ratio.
- Alignment-related feature.

The evaluation results are presented through the interface with visual indicators and explanations.

### 2. Design Guidance & Recommendations

This path assists the designer before creating a new design.

The user selects three inputs:

- **Design Type:** Poster, Social Media Post, Business Card, or Logo.
- **Industry:** Restaurants, Technology, Fashion, or Medical.
- **Preferred Style:** Modern, Classic, Minimal, or Bold.

Based on the selected combination, the Guidance Assistant searches its recommendation knowledge base and provides suggestions related to:

- Color combinations.
- Typography and font choices.
- Design composition.
- Image placement.
- Contrast and spacing.

When no predefined combination matches the user's selections, the system provides general design recommendations.

---

## Expert System Architecture

The system is built around the main components of a knowledge-based expert system.

### 1. Knowledge Base

The knowledge base contains design evaluation rules and recommendation knowledge.

The evaluation rules are organized into six groups, with 25 rules in total:

| Rule Group | Number of Rules |
|---|---:|
| Color Harmony | 4 |
| Visual Balance | 4 |
| Contrast | 4 |
| Typography | 6 |
| White Space | 4 |
| Alignment & Proximity (C.R.A.P.) | 3 |
| **Total** | **25** |

The rules are represented using condition-result structures (IF–THEN).

The system also contains design principles documented in `principles.py`, including contrast, repetition, alignment, proximity, white space, and visual hierarchy.

### 2. Inference Engine

The inference engine evaluates the available information using the knowledge base.

The project includes forward and backward reasoning paths:

- **Forward Chaining:** applies evaluation rules to the features extracted from an uploaded design and derives evaluation results.
- **Backward / Goal-Oriented Reasoning:** supports the guidance path by starting from the designer's selected requirements and looking for matching recommendation knowledge.

The evaluation engine checks rule conditions, applies their corresponding score impacts, and produces explanatory messages.

The final evaluation score is constrained to the range of 0–100.

### 3. Working Memory

Working memory temporarily stores the information required during the reasoning process.

In the evaluation path, the `features` dictionary stores the extracted image features before they are passed to the inference engine.

This information is used during the current evaluation process and is not intended to be a permanent database.

### 4. Dataset

The project uses the **Fine Art Color & Composition Dataset**.

- Format: CSV.
- Records: 4,000.
- Columns: 15.
- Target categories:
  - `Low_Aesthetic`
  - `Medium_Aesthetic`
  - `High_Aesthetic`

The dataset is used to extract statistical thresholds for selected visual features, including color harmony, composition balance, and contrast.

These thresholds help define the criteria used by the evaluation rules.

The dataset is not used to train a machine learning prediction model in this project.

---

## Technologies & Libraries

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Streamlit | Interactive web interface |
| OpenCV | Image processing and visual feature extraction |
| NumPy | Numerical operations |
| Pillow (PIL) | Image loading and handling |
| CSV | Dataset reading and threshold extraction |

---

## Project Structure

```text
DesignExpertSystem/
│
├── streamlit_app.py
├── main.py
├── requirements.txt
├── README.md
├── run.bat
├── 1.jpg
│
├── examples/
│   └── fine_art_aesthetic_dataset.csv
│
└── src/
    ├── knowledge/
    │   ├── rules.py
    │   ├── principles.py
    │   └── threshold_extractor.py
    │
    ├── image_analyzer/
    │   ├── contrast.py
    │   ├── color.py
    │   └── composition.py
    │
    ├── inference_engine/
    │   └── engine.py
    │
    ├── evaluation/
    │   └── analyzer.py
    │
    ├── guidance/
    │   └── assistant.py
    │
    └── utils/
        └── report.py
```

---

## Installation & Setup

### Requirements

- Python 3.7 or later.
- pip package manager.

### 1. Clone the Repository

```bash
git clone https://github.com/Aya-ys/DesignExpertSystem.git
cd DesignExpertSystem
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit Application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

### 4. Run the Command-Line Interface (Optional)

```bash
python main.py
```

The project also includes `run.bat` for launching the command-line version on Windows.

---

## Evaluation Scoring

The evaluation engine starts with an initial score of 100.

When a rule condition is satisfied, the corresponding rule result modifies the score according to its defined impact.

The final score is limited to the range of 0–100.

| Score Range | Evaluation |
|---|---|
| 85–100 | Excellent |
| 70–84 | Good |
| 50–69 | Acceptable |
| Below 50 | Weak |

The system also provides explanatory feedback for the rules that are triggered during evaluation.

---

## Important Implementation Notes

- This project is a **rule-based expert system**, not a trained machine learning model.
- The knowledge base is essential to the system's reasoning and recommendation process.
- The CSV dataset contributes statistical thresholds; it is not a replacement for the knowledge base.
- The recommendation assistant uses predefined combinations and provides general guidance when no exact combination is available.
- Some design principles are represented in the knowledge base as rules, while not every principle is independently detected from image pixels.
- The evaluation output should be understood as a rule-based assessment rather than a professional guarantee of design quality.

---

## Project Goal

The goal of DesignExpertSystem is to demonstrate how expert-system concepts can be applied to graphic design.

By combining a knowledge base, inference mechanisms, and working memory, the project provides an interactive environment for evaluating existing designs and guiding designers toward more structured design decisions.

**Developed with Python and Streamlit.**
