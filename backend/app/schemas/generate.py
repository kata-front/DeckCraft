from typing import Annotated, Literal

from pydantic import BaseModel, Field


class GeneratePayload(BaseModel):
    prompt: str


class BBox(BaseModel):
    x: float = Field(description="X — отступ от левого края, дюймы (0..10)")
    y: float = Field(description="Y — отступ от верхнего края, дюймы (0..5.625)")
    w: float = Field(description="Ширина, дюймы")
    h: float = Field(description="Высота, дюймы")


class Paragraph(BaseModel):
    text: str
    bullet: bool = Field(False, description="Сделать пунктом списка")
    level: int = Field(0, description="Уровень вложенности 0..3 для bullet")
    bold: bool = False
    italic: bool = False
    fontSize: int | None = Field(
        None, description="Размер шрифта, если отличается от базового"
    )
    color: str | None = Field(
        None, description="Hex без #, если отличается от базового"
    )


class TextBlock(BaseModel):
    type: Literal["text"] = "text"
    bbox: BBox
    paragraphs: list[Paragraph] = Field(
        ...,
        min_length=1,
        description=(
            "Абзацы текста. Заголовок слайда — один абзац без bullet. "
            "Список тезисов — несколько абзацев с bullet=true."
        ),
    )
    fontSize: int = Field(18, description="Базовый размер шрифта, pt")
    fontFace: str = Field("Arial", description="Название шрифта")
    color: str = Field("363636", description="Базовый цвет текста, hex без #")
    align: Literal["left", "center", "right"] = "left"
    valign: Literal["top", "middle", "bottom"] = "top"
    fill: str | None = Field(
        None, description="Цвет фона блока, hex без #, null — прозрачный"
    )


class ShapeBlock(BaseModel):
    type: Literal["shape"] = "shape"
    shape: Literal[
        "rect",
        "roundRect",
        "ellipse",
        "line",
        "triangle",
        "diamond",
        "rightArrow",
        "chevron",
        "star5",
    ] = "rect"
    bbox: BBox
    fill: str | None = Field(
        None, description="Цвет заливки, hex без #, null — прозрачный"
    )
    line: str | None = Field(
        None, description="Цвет обводки, hex без #, null — без обводки"
    )
    lineWidth: float | None = Field(None, description="Толщина обводки, pt")


class ImageBlock(BaseModel):
    type: Literal["image"] = "image"
    bbox: BBox
    url: str = Field(description="Публичный URL картинки")
    alt: str | None = None


Element = Annotated[
    TextBlock | ShapeBlock | ImageBlock,
    Field(discriminator="type"),
]


class Slide(BaseModel):
    background: str = Field("FFFFFF", description="Цвет фона слайда, hex без #")
    elements: list[Element]
    notes: str | None = Field(None, description="Заметки докладчика")


class Presentation(BaseModel):
    title: str
    theme: Literal["corporate", "minimal", "startup", "academic"] = "minimal"
    slides: list[Slide]
