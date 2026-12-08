from modeltranslation.translator import (
    TranslationOptions,
    translator,
)

from .models import (
    TrainingField,
    Program,
)


class TrainingFieldTranslationOptions(
    TranslationOptions,
):
    fields = (
        "title",
        "summary",
    )


class ProgramTranslationOptions(
    TranslationOptions,
):
    fields = (
        "title",
        "description",
        "trainer",
        "duration",
        "location",
    )


translator.register(
    TrainingField,
    TrainingFieldTranslationOptions,
)

translator.register(
    Program,
    ProgramTranslationOptions,
)
