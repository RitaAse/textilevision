
# TextileVision
### AI-Powered Textile Design & Creative Workflow Automation

![Status](https://img.shields.io/badge/Status-Active%20Development-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-OpenCV-green)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)

## Project Overview

TextileVision is an AI-powered computer vision and software automation project designed to support textile designers, creative development teams and digital production workflows.

The project explores how artificial intelligence, computer vision and conventional image-processing techniques can be combined to automate repetitive creative tasks, including colour analysis, colour separation, colourway generation, pattern recognition and digital asset preparation.

Rather than replacing creative judgement, TextileVision aims to provide intelligent tools that enable creative professionals to work more efficiently while maintaining control over design decisions.

The project adopts a modular software architecture, with an emphasis on computational efficiency, reproducibility, usability and measurable business value.



## Business Problem

Textile design and creative production workflows can involve repetitive and time-consuming image-processing tasks, including:

- Identifying and analysing colours within complex textile designs.
- Manually selecting and separating colour regions.
- Creating alternative colourways while preserving original design elements.
- Identifying repeating patterns and preparing seamless designs.
- Preparing and exporting digital assets for further editing.
- Processing multiple designs consistently.

Although conventional image-editing software provides extensive functionality, selected tasks may still require significant manual intervention.

TextileVision investigates how computer vision, machine learning and software automation can streamline these processes, reduce repetitive workloads and support creative exploration.


## Project Objectives

- Automatically identify and extract dominant colours from textile images.
- Quantify the distribution of colours within a design.
- Separate images into individual colour regions.
- Generate alternative colourways while preserving design patterns.
- Automate the preparation and export of creative assets.
- Provide an interactive interface that maintains designer control.


## Proposed Solution Architecture

TextileVision is designed as a modular image-processing system consisting of five functional layers:

1. Input and Validation
   - Image upload
   - File validation
   - Image preprocessing and enhancement

2. Computer Vision and Machine Learning
   - Colour space transformations
   - Dominant colour extraction
   - Image segmentation
   - Pattern repeat detection

3. Creative Workflow Automation
   - Colour separation
   - Interactive recolouring
   - Alternative colourway generation
   - Batch image processing

4. User Interaction
   - Interactive Streamlit application
   - Configurable processing parameters
   - Real-time previews
   - Human review and validation

5. Output and Integration
   - Processed image exports
   - Individual colour masks
   - Editable creative assets
   - Structured colour metadata
   - Batch export packages

The architecture separates core image-processing algorithms from the user interface, supporting maintainability, testing and potential integration with external creative applications.

The system is being implemented incrementally, with completed functionality documented in the Current Implementation section.


## Current Implementation

The initial implementation focuses on automated colour analysis using computer vision and unsupervised machine learning.

### Image Preprocessing

- Image loading and orientation correction.
- RGB image conversion.
- Aspect-ratio-preserving image resizing.
- CIELAB colour space conversion.
- Pixel-level data preparation.

### Automated Colour Extraction

K-Means clustering is used to group pixels with similar colour characteristics and identify representative colours within an image.

The application extracts:

- Dominant colours.
- RGB and HEX colour values.
- CIELAB colour values.
- Pixel counts per colour.
- Percentage coverage of each colour.

### Colour Quantization

The original image is reconstructed using the extracted colour palette.

This provides a foundation for subsequent colour separation, design simplification and interactive recolouring.

### Reporting and Data Export

The application generates:

- Visual colour analysis reports.
- Extracted colour palettes in JSON format.
- Quantitative evaluation reports.

## Visual Demonstration

![Automated Colour Analysis](assets/colour_analysis_report.png)

The demonstration shows the original textile design, its reconstructed version and the automatically extracted colour palette.

## Technical Approach

The image-processing pipeline follows six stages:

1. Image loading and validation.
2. Image resizing and preprocessing.
3. Conversion from RGB to CIELAB colour space.
4. Pixel sampling and K-Means clustering.
5. Pixel classification and image reconstruction.
6. Colour analysis, reporting and data export.

CIELAB was selected because it is designed to represent perceived colour differences more uniformly than RGB.

To reduce computational requirements, the clustering model is fitted on a random sample of up to 50,000 pixels. The fitted model is subsequently used to classify every pixel in the analysis image.

## Initial Evaluation

The initial implementation was evaluated using a programmatically generated textile image with five predefined colours and known ground-truth pixel values.

The synthetic image contained 640,000 pixels.

| Evaluation Metric | Result |
|---|---:|
| Original colours | 5 |
| Recovered colours | 5 |
| Palette recovery rate | 100% |
| Pixel reconstruction accuracy | 100% |
| Mean coverage error | 0.00 percentage points |
| Mean Absolute Error (RGB) | 0.00 |
| Processing time | 0.225 seconds |
| Training pixels | 50,000 |
| Total classified pixels | 640,000 |
| Reproducibility across two runs | Confirmed |

The model recovered all five original colours while using approximately 7.81% of the available pixels for model fitting.

All image pixels were subsequently classified, resulting in an exact reconstruction of the controlled synthetic design.

These results demonstrate the feasibility of the initial approach under controlled conditions. They do not establish equivalent performance on real-world textile photographs.

Detailed results are available in [evaluation_results.json](assets/evaluation_results.json).


## Evaluation Framework

TextileVision is being evaluated across three dimensions.

### Technical Performance

- Colour palette recovery
- Colour segmentation accuracy
- Pixel reconstruction accuracy
- Perceptual colour differences
- Pattern repeat detection accuracy
- Preservation of original design structures

### Software Engineering Performance

- Processing runtime
- Computational efficiency
- Memory consumption
- Reproducibility
- Input validation and error handling
- Automated testing
- Batch-processing performance

### Business and Workflow Value

- Reduction in manual image-processing time
- Automation of repetitive creative tasks
- Consistency of generated outputs
- Usability and creative control
- Suitability of exported assets for downstream workflows

The evaluation will use controlled synthetic images and real-world textile photographs to assess both algorithm correctness and practical applicability.

Where appropriate, automated workflows will be benchmarked against equivalent manual image-editing processes.



## Potential Business Value

TextileVision explores the application of AI and software automation across textile design, creative development and digital production preparation.

| Business Area | Potential Value |
|---|---|
| Creative Development | Reduce repetitive image-editing tasks and support design exploration |
| Textile Design | Enable efficient colour analysis and alternative colourway generation |
| Production Preparation | Support automated colour separation and digital asset preparation |
| Operational Efficiency | Reduce manual processing effort through repeatable workflows |
| Digital Transformation | Demonstrate opportunities for integrating AI and automation into existing creative processes |
| Knowledge and Data Management | Generate structured colour metadata for downstream applications |

The project prioritises practical business value rather than the use of AI for its own sake.

Conventional image-processing algorithms are used where they provide simpler, more efficient or more reliable solutions than machine learning.

Operational benefits will be quantified through subsequent workflow benchmarking and real-world evaluation.


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenCV | Computer vision and image processing |
| NumPy | Image and numerical operations |
| Scikit-learn | Machine learning |
| Pillow | Image handling |
| Matplotlib | Visual reporting |
| Streamlit | Planned interactive user interface |
| Pytest | Planned automated testing |
| Git and GitHub | Version control and documentation |

## Project Structure

```text
textilevision/
├── assets/
│   ├── colour_analysis_report.png
│   ├── evaluation_results.json
│   └── extracted_palette.json
├── data/
│   └── samples/
│       └── synthetic_textile_01.png
├── scripts/
│   ├── generate_samples.py
│   ├── check_preprocessing.py
│   ├── demo_colour_extraction.py
│   └── evaluate_colour_extraction.py
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   └── colour_extraction.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.12
- Git

### Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

### Generate Sample Data

```bash
python -m scripts.generate_samples
```

### Verify Image Preprocessing

```bash
python -m scripts.check_preprocessing
```

### Run Colour Analysis

```bash
python -m scripts.demo_colour_extraction
```

### Run Quantitative Evaluation

```bash
python -m scripts.evaluate_colour_extraction
```

Generated reports and evaluation results are saved in the `data/outputs/` directory.

## Current Limitations

- Initial evaluation is limited to one controlled synthetic textile image.
- The number of colours must currently be specified by the user.
- Random pixel sampling may underrepresent very small colour regions.
- Image resizing may alter fine details and introduce intermediate colours.
- Real-world lighting, fabric texture and image noise require further evaluation.
- Digital colour values do not directly represent physical dye formulations or production-ready colour specifications.

## Development Roadmap

### Completed

- [x] Project scoping and environment setup
- [x] Synthetic textile image generation
- [x] Image preprocessing
- [x] CIELAB colour space conversion
- [x] Dominant colour extraction
- [x] Colour quantization
- [x] Visual reporting and JSON export
- [x] Initial quantitative evaluation

### Upcoming

- [ ] Real-world textile image evaluation
- [ ] Colour segmentation and mask generation
- [ ] Interactive recolouring
- [ ] Creative asset export
- [ ] Streamlit application
- [ ] Automated software testing
- [ ] Pattern repeat analysis
- [ ] Batch image-processing workflows

## Responsible Development

TextileVision is designed to assist creative professionals rather than replace their creative judgement.

Processed outputs will remain subject to human review and validation.

The project uses synthetic, self-produced or appropriately licensed textile images for development and evaluation.

## Project Status

This project is under active development. The initial colour analysis and image reconstruction functionality has been implemented and evaluated under controlled conditions.

## Author

Rita Asemota

MSc Data-Driven Design

## Disclaimer

TextileVision is an independent portfolio project exploring potential applications of computer vision and software automation within the textile and fashion industry.
