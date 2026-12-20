export type PromptFormValues = {
  prompt: string;
};

type PresentationTheme = "corporate" | "minimal" | "startup" | "academic";

type SlideElement = {
  type: 'text' | 'image'
  content: string
}

type SlideContent = {
  title: string
  elements: SlideElement[]
}

export type Presentation = {
  theme: PresentationTheme
  title: string;
  slides: SlideContent[]
}