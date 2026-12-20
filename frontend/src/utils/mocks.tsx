// utils/mock.ts
import type { Presentation } from "./types";

export const MOCK_PRESENTATION: Presentation = {
  theme: "startup",
  title: "AI Presentation Generator — Pitch Deck",
  slides: [
    {
      title: "Проблема",
      elements: [
        { type: "text", content: "Создание презентаций вручную занимает 4–6 часов" },
        { type: "text", content: "60% времени уходит на дизайн, а не на смысл" },
        { type: "text", content: "Существующие инструменты требуют ручной вёрстки каждого слайда" },
      ],
    },
    {
      title: "Решение",
      elements: [
        { type: "text", content: "Пользователь пишет промт в одном поле" },
        { type: "text", content: "LLM генерирует структуру: заголовки, тезисы, цифры" },
        { type: "text", content: "PptxGenJS собирает готовый .pptx за 3 секунды" },
        { type: "text", content: "Пользователь скачивает и редактирует в PowerPoint" },
      ],
    },
    {
      title: "Рынок",
      elements: [
        { type: "text", content: "TAM: $2.4B — глобальный рынок презентационного ПО" },
        { type: "text", content: "SAM: $340M — AI-инструменты для бизнеса" },
        { type: "text", content: "SOM: $12M — малый бизнес и фрилансеры в СНГ и ЕС" },
      ],
    },
    {
      title: "Бизнес-модель",
      elements: [
        { type: "text", content: "Freemium: 3 бесплатные презентации в месяц" },
        { type: "text", content: "Pro: $9/мес — безлимит, темы, экспорт в PDF" },
        { type: "text", content: "Team: $29/мес — корпоративные шаблоны и брендинг" },
      ],
    },
    {
      title: "Roadmap",
      elements: [
        { type: "text", content: "Q1 2026: MVP — промт → .pptx с 4 шаблонами" },
        { type: "text", content: "Q2 2026: Layout resolver + 10 шаблонов" },
        { type: "text", content: "Q3 2026: Генерация изображений через DALL·E" },
        { type: "text", content: "Q4 2026: Командная работа и шаблоны бренда" },
      ],
    },
  ],
};