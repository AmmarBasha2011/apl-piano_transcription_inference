"""مولّد تلقائياً — مكتبة piano_transcription_inference لـ APL.

مكتبة piano_transcription_inference للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية piano_transcription_inference، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIANO_TRANSCRIPTION_INFERENCE_FUNCS = {
    "بيانو_ترانسكريبتيون_ينفيرينك_بيانو_فاد_بيدال_ديتيكتيون_ويث_ونسيت_وفسيت_ريجريس": "piano_transcription_inference.piano_vad.pedal_detection_with_onset_offset_regress",
    "بيانو_ترانسكريبتيون_ينفيرينك_بيانو_فاد_نوت_ديتيكتيون_ويث_ونسيت_وفسيت_ريجريس": "piano_transcription_inference.piano_vad.note_detection_with_onset_offset_regress",
    "بيانو_ترانسكريبتيون_ينفيرينك_بيتورتش_وتيلس_ألحق_إلى_قاموس": "piano_transcription_inference.pytorch_utils.append_to_dict",
    "بيانو_ترانسكريبتيون_ينفيرينك_بيتورتش_وتيلس_فوروارد": "piano_transcription_inference.pytorch_utils.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_بيتورتش_وتيلس_موف_بيانات_إلى_ديفيك": "piano_transcription_inference.pytorch_utils.move_data_to_device",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_اكاوستيك_موديل_C_رن_8_دروباوت": "piano_transcription_inference.models.AcousticModelCRnn8Dropout",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_اكاوستيك_موديل_C_رن_8_دروباوت_فوروارد": "piano_transcription_inference.models.AcousticModelCRnn8Dropout.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_اكاوستيك_موديل_C_رن_8_دروباوت_ينيت_ويغت": "piano_transcription_inference.models.AcousticModelCRnn8Dropout.init_weight",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_بيدال_CRNN": "piano_transcription_inference.models.Regress_pedal_CRNN",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_بيدال_CRNN_فوروارد": "piano_transcription_inference.models.Regress_pedal_CRNN.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_بيدال_CRNN_ينيت_ويغت": "piano_transcription_inference.models.Regress_pedal_CRNN.init_weight",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_ونسيت_وفسيت_فرام_فيلوسيتي_CRNN": "piano_transcription_inference.models.Regress_onset_offset_frame_velocity_CRNN",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_ونسيت_وفسيت_فرام_فيلوسيتي_CRNN_فوروارد": "piano_transcription_inference.models.Regress_onset_offset_frame_velocity_CRNN.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ريجريس_ونسيت_وفسيت_فرام_فيلوسيتي_CRNN_ينيت_ويغت": "piano_transcription_inference.models.Regress_onset_offset_frame_velocity_CRNN.init_weight",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_كونف_بلوك": "piano_transcription_inference.models.ConvBlock",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_كونف_بلوك_فوروارد": "piano_transcription_inference.models.ConvBlock.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_كونف_بلوك_ينيت_ويغت": "piano_transcription_inference.models.ConvBlock.init_weight",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_نوت_بيدال": "piano_transcription_inference.models.Note_pedal",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_نوت_بيدال_حمّل_حالة_قاموس": "piano_transcription_inference.models.Note_pedal.load_state_dict",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_نوت_بيدال_فوروارد": "piano_transcription_inference.models.Note_pedal.forward",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ينيت_بن": "piano_transcription_inference.models.init_bn",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ينيت_جرو": "piano_transcription_inference.models.init_gru",
    "بيانو_ترانسكريبتيون_ينفيرينك_موديلس_ينيت_لير": "piano_transcription_inference.models.init_layer",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_إنشاء_فولدير": "piano_transcription_inference.utilities.create_folder",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_اقرأ_ميدي": "piano_transcription_inference.utilities.read_midi",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_اكتب_يفينتس_إلى_ميدي": "piano_transcription_inference.utilities.write_events_to_midi",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_جلب_فيلينام": "piano_transcription_inference.utilities.get_filename",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_حشو_ترونكات_تسلسل": "piano_transcription_inference.utilities.pad_truncate_sequence",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_حمّل_اوديو": "piano_transcription_inference.utilities.load_audio",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور": "piano_transcription_inference.utilities.RegressionPostProcessor",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_اوتبوت_قاموس_إلى_ديتيكتيد_بيدالس": "piano_transcription_inference.utilities.RegressionPostProcessor.output_dict_to_detected_pedals",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_اوتبوت_قاموس_إلى_ديتيكتيد_نوتيس": "piano_transcription_inference.utilities.RegressionPostProcessor.output_dict_to_detected_notes",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_اوتبوت_قاموس_إلى_ميدي_يفينتس": "piano_transcription_inference.utilities.RegressionPostProcessor.output_dict_to_midi_events",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_اوتبوت_قاموس_إلى_نوت_بيدال_اريس": "piano_transcription_inference.utilities.RegressionPostProcessor.output_dict_to_note_pedal_arrays",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_جلب_بيناريزيد_اوتبوت_فروم_ريجريسيون": "piano_transcription_inference.utilities.RegressionPostProcessor.get_binarized_output_from_regression",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_ديتيكتيد_بيدالس_إلى_يفينتس": "piano_transcription_inference.utilities.RegressionPostProcessor.detected_pedals_to_events",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_ديتيكتيد_نوتيس_إلى_يفينتس": "piano_transcription_inference.utilities.RegressionPostProcessor.detected_notes_to_events",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_ريجريسيون_بوست_بروسيسور_هل_مونوتونيك_نيغباور": "piano_transcription_inference.utilities.RegressionPostProcessor.is_monotonic_neighbour",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_صحيح_16_إلى_عشري_32": "piano_transcription_inference.utilities.int16_to_float32",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_عشري_32_إلى_صحيح_16": "piano_transcription_inference.utilities.float32_to_int16",
    "بيانو_ترانسكريبتيون_ينفيرينك_وتيليتيس_نوت_إلى_فريق": "piano_transcription_inference.utilities.note_to_freq",
    "بيانو_ترانسكريبتيون_ينفيرينك_ينفيرينك_بيانو_ترانسكريبتيون": "piano_transcription_inference.inference.PianoTranscription",
    "بيانو_ترانسكريبتيون_ينفيرينك_ينفيرينك_بيانو_ترانسكريبتيون_ترانسكريب": "piano_transcription_inference.inference.PianoTranscription.transcribe",
    "بيانو_ترانسكريبتيون_ينفيرينك_ينفيرينك_بيانو_ترانسكريبتيون_ديفرام": "piano_transcription_inference.inference.PianoTranscription.deframe",
    "بيانو_ترانسكريبتيون_ينفيرينك_ينفيرينك_بيانو_ترانسكريبتيون_ينفرام": "piano_transcription_inference.inference.PianoTranscription.enframe",
}

PIANO_TRANSCRIPTION_INFERENCE_CONSTS = {
}

IMPORT_MODULES = ['piano_transcription_inference', 'piano_transcription_inference.inference', 'piano_transcription_inference.models', 'piano_transcription_inference.piano_vad', 'piano_transcription_inference.pytorch_utils', 'piano_transcription_inference.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:piano_transcription_inference)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIANO_TRANSCRIPTION_INFERENCE_HELP = [
    "# piano_transcription_inference - مكتبة piano_transcription_inference للغة APL",
]

_PIANO_TRANSCRIPTION_INFERENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piano_transcription_inference_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIANO_TRANSCRIPTION_INFERENCE_CONSTS:
        return PIANO_TRANSCRIPTION_INFERENCE_CONSTS[word]
    if word in PIANO_TRANSCRIPTION_INFERENCE_FUNCS:
        return PIANO_TRANSCRIPTION_INFERENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIANO_TRANSCRIPTION_INFERENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIANO_TRANSCRIPTION_INFERENCE_TOKEN.sub(_piano_transcription_inference_replace, text)
