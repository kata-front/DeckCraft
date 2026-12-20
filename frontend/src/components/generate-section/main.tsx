"use client";

import { PromptFormValues } from "@/utils/types";
import { FC, useRef } from "react";
import { useForm } from "react-hook-form";
import GeneratePptxButton from "./GeneratePptxButton";
import { MOCK_PRESENTATION } from "@/utils/mocks";

const GeneratePage: FC = () => {
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm({
    mode: "onBlur",
    defaultValues: {
        prompt: ''
    }
  });

  const onSubmit = (data: PromptFormValues)=>{
    console.log(data);
  }

  return (
    <div>
      <h1>Lets generate presentation</h1>
      <form onSubmit={handleSubmit(onSubmit)}>
      <textarea
        style={{
            fieldSizing: "content",
        }}
        className={""}
        placeholder="Промпт"
        {...register("prompt", {
            required: 'Промт не может быть пустым',
            minLength: { value: 10, message: "Слишком короткий промт" },
            maxLength: { value: 4000, message: "Превышен лимит символов" },
        })}
      />
      {errors.prompt && <p>{errors.prompt.message}</p>}
      <button
        disabled={isSubmitting}
        type={"submit"}
      >
        Generate
      </button>
      </form>
      <GeneratePptxButton presentation_data={MOCK_PRESENTATION}/>
    </div>
  );
};

export default GeneratePage;
