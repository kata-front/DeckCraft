"use client";

import type { Presentation } from "@/utils/types";
import { type FC, useState } from "react";

type GeneratePptxButtonProps = {
  presentation_data: Presentation | null;
};

const GeneratePptxButton: FC<GeneratePptxButtonProps> = ({
  presentation_data,
}) => {
  const [isGenerating, setIsGenerating] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const handleGeneratePptx = async () => {
    if (!presentation_data) {
      setError("Нет данных для генерации.");
      return;
    }

    setIsGenerating(true);
    setError(null);

    try {
      const PptxGenJS = (await import("pptxgenjs")).default;

      const pptx = new PptxGenJS();

      pptx.author = "AI Presentation Generator";
      pptx.title = presentation_data.title;

      presentation_data.slides.forEach((slide_data) => {
        const slide = pptx.addSlide();

        slide.addText(slide_data.title, {
          x: 0.5,
          y: 0.3,
          w: "90%",
          fontSize: 32,
          bold: true,
          color: "363636",
        });

        const textElements = slide_data.elements
          .filter((el) => el.type === "text")
          .map((el) => ({
            text: el.content,
            options: {
                bullet: true,
                fontSize: 18,
                breakLine: true,
            }
          }));

        if (textElements.length > 0) {
          slide.addText(textElements, {
            x: 0.5,
            y: 1.5,
            w: "90%",
            h: "70%",
            valign: "top",
          });
        }
      });

      const filename = `${presentation_data.title || "presentation"}.pptx`;
      await pptx.writeFile({ fileName: filename });
    } catch (err) {
      console.error("Ошибка генерации PPTX:", err);
      setError("Не удалось сгенерировать презентацию. Попробуйте ещё раз.");
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div>
      <button
        onClick={handleGeneratePptx}
        disabled={isGenerating || !presentation_data}
        className="px-4 py-2 bg-violet-600 text-white rounded-lg disabled:opacity-50"
      >
        {isGenerating ? "Генерация..." : "Скачать .pptx"}
      </button>
      {error && <p className="text-red-500 text-sm mt-2">{error}</p>}
    </div>
  );
};

export default GeneratePptxButton;