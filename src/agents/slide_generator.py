import os
from pptx import Presentation
from pptx.util import Inches


class SlideGenerator:
    def __init__(self, output_path="output/"):
        self.output_path = output_path
        os.makedirs(self.output_path, exist_ok=True)

    def create_slide_deck(self, title, bullet_points):
        prs = Presentation()

        # Title slide
        slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = title

        # Content slides (5 bullet points per slide)
        for i in range(0, len(bullet_points), 5):
            slide_layout = prs.slide_layouts[1]
            slide = prs.slides.add_slide(slide_layout)
            slide.shapes.title.text = f"{title} (part {i//5 + 1})"
            content_shape = slide.placeholders[1]

            for bullet in bullet_points[i:i+5]:
                p = content_shape.text_frame.add_paragraph()
                p.text = bullet

        # Save after all slides are added
        pptx_path = os.path.join(self.output_path, f"{title}.pptx")
        prs.save(pptx_path)
        print(f"PowerPoint presentation saved at: {pptx_path}")


if __name__ == "__main__":
    sample_title = "The Future of AI"
    sample_bullets = [
        "AI is transforming industries.",
        "Ethical considerations are paramount.",
        "Collaboration between humans and AI is key.",
        "The future job landscape will change.",
        "Continuous learning will be essential."
    ]

    slide_generator = SlideGenerator()
    slide_generator.create_slide_deck(sample_title, sample_bullets)
