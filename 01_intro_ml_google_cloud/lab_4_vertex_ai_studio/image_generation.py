import typing
import vertexai
import IPython.display
from PIL import Image as PIL_Image
from PIL import ImageOps as PIL_ImageOps
from vertexai.preview.vision_models import ImageGenerationModel

# We used the imagen model to generate the pictures


def display_image(
    image,
    max_width: int = 600,
    max_height: int = 350,
) -> None:
    pil_image = typing.cast(PIL_Image.Image, image._pil_image)
    if pil_image.mode != "RGB":
        pil_image = pil_image.convert("RGB")
    image_width, image_height = pil_image.size
    if max_width < image_width or max_height < image_height:
        pil_image = PIL_ImageOps.contain(pil_image, (max_width, max_height))
    IPython.display.display(pil_image)


vertexai.init(project="qwiklabs-gcp-03-fc930a5862b9", location="us-central1")

generation_model = ImageGenerationModel.from_pretrained("imagen-4.0-generate-001")

images = generation_model.generate_images(
    prompt="\
\
A close-up, photorealistic image of a single honeybee collecting pollen from a vibrant purple lavender flower, with a softly blurred garden background.",
    number_of_images=4,
    aspect_ratio="1:1",
    negative_prompt="",
    person_generation="allow_all",
    safety_filter_level="block_few",
    add_watermark=True,
)

display_image(images[0])