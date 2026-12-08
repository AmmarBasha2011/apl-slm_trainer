"""مولّد تلقائياً — مكتبة slm_trainer لـ APL.

مكتبة slm_trainer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slm_trainer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLM_TRAINER_FUNCS = {
    "سلم_ترينير_إعداد_ترينينج_كونفيجس_ترينينج_إعداد": "slm_trainer.config.training_configs.TrainingConfig",
    "سلم_ترينير_إعداد_ترينينج_كونفيجس_ترينينج_إعداد_يفيكتيف_باتش_حجم": "slm_trainer.config.training_configs.TrainingConfig.effective_batch_size",
    "سلم_ترينير_إعداد_ترينينج_كونفيجس_جلب_ترينينج_إعداد": "slm_trainer.config.training_configs.get_training_config",
    "سلم_ترينير_إعداد_موديل_كونفيجس_جلب_موديل_إعداد": "slm_trainer.config.model_configs.get_model_config",
    "سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد": "slm_trainer.config.model_configs.ModelConfig",
    "سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد_إجمالي_بارامس": "slm_trainer.config.model_configs.ModelConfig.total_params",
    "سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد_إجمالي_بارامس_ميليونس": "slm_trainer.config.model_configs.ModelConfig.total_params_millions",
    "سلم_ترينير_ترينير_SLM_ترينير": "slm_trainer.trainer.SLMTrainer",
    "سلم_ترينير_ترينير_SLM_ترينير_ترين": "slm_trainer.trainer.SLMTrainer.train",
    "سلم_ترينير_ترينير_SLM_ترينير_جينيرات": "slm_trainer.trainer.SLMTrainer.generate",
    "سلم_ترينير_ترينير_SLM_ترينير_حمّل": "slm_trainer.trainer.SLMTrainer.load",
    "سلم_ترينير_ترينير_SLM_ترينير_ساف": "slm_trainer.trainer.SLMTrainer.save",
    "سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين": "slm_trainer.training.trainer_engine.TrainingEngine",
    "سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين": "slm_trainer.training.trainer_engine.TrainingEngine.train",
    "سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين_ستيب": "slm_trainer.training.trainer_engine.TrainingEngine.train_step",
    "سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين_يبوتش": "slm_trainer.training.trainer_engine.TrainingEngine.train_epoch",
    "سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_يفالوات": "slm_trainer.training.trainer_engine.TrainingEngine.evaluate",
    "سلم_ترينير_ترينينج_داتاسيت_بيانات_كولاتور": "slm_trainer.training.dataset.DataCollator",
    "سلم_ترينير_ترينينج_داتاسيت_قسّم_داتاسيت": "slm_trainer.training.dataset.split_dataset",
    "سلم_ترينير_ترينينج_داتاسيت_نص_داتاسيت": "slm_trainer.training.dataset.TextDataset",
    "سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء": "slm_trainer.training.callbacks.ProgressCallback",
    "سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_باتش_نهاية": "slm_trainer.training.callbacks.ProgressCallback.on_batch_end",
    "سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_يبوتش_بداية": "slm_trainer.training.callbacks.ProgressCallback.on_epoch_begin",
    "سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_يبوتش_نهاية": "slm_trainer.training.callbacks.ProgressCallback.on_epoch_end",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء": "slm_trainer.training.callbacks.LoggingCallback",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ترين_بداية": "slm_trainer.training.callbacks.LoggingCallback.on_train_begin",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ترين_نهاية": "slm_trainer.training.callbacks.LoggingCallback.on_train_end",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ستيب_نهاية": "slm_trainer.training.callbacks.LoggingCallback.on_step_end",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_يبوتش_بداية": "slm_trainer.training.callbacks.LoggingCallback.on_epoch_begin",
    "سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_يبوتش_نهاية": "slm_trainer.training.callbacks.LoggingCallback.on_epoch_end",
    "سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء": "slm_trainer.training.callbacks.CheckpointCallback",
    "سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء_عند_ستيب_نهاية": "slm_trainer.training.callbacks.CheckpointCallback.on_step_end",
    "سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء_عند_يبوتش_نهاية": "slm_trainer.training.callbacks.CheckpointCallback.on_epoch_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء": "slm_trainer.training.callbacks.Callback",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_باتش_بداية": "slm_trainer.training.callbacks.Callback.on_batch_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_باتش_نهاية": "slm_trainer.training.callbacks.Callback.on_batch_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ترين_بداية": "slm_trainer.training.callbacks.Callback.on_train_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ترين_نهاية": "slm_trainer.training.callbacks.Callback.on_train_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ستيب_نهاية": "slm_trainer.training.callbacks.Callback.on_step_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_يبوتش_بداية": "slm_trainer.training.callbacks.Callback.on_epoch_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_يبوتش_نهاية": "slm_trainer.training.callbacks.Callback.on_epoch_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة": "slm_trainer.training.callbacks.CallbackList",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_باتش_بداية": "slm_trainer.training.callbacks.CallbackList.on_batch_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_باتش_نهاية": "slm_trainer.training.callbacks.CallbackList.on_batch_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ترين_بداية": "slm_trainer.training.callbacks.CallbackList.on_train_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ترين_نهاية": "slm_trainer.training.callbacks.CallbackList.on_train_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ستيب_نهاية": "slm_trainer.training.callbacks.CallbackList.on_step_end",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_يبوتش_بداية": "slm_trainer.training.callbacks.CallbackList.on_epoch_begin",
    "سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_يبوتش_نهاية": "slm_trainer.training.callbacks.CallbackList.on_epoch_end",
    "سلم_ترينير_توكينيزير_ترينير_ترين_توكينيزير_فروم_نص": "slm_trainer.tokenizer.trainer.train_tokenizer_from_text",
    "سلم_ترينير_توكينيزير_ترينير_ترين_سينتينسيبيك_توكينيزير": "slm_trainer.tokenizer.trainer.train_sentencepiece_tokenizer",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير": "slm_trainer.tokenizer.tokenizer.SLMTokenizer",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ترين": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.train",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_حمّل": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.load",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ديكود": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.decode",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ساف": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.save",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_فروم_بريترينيد": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.from_pretrained",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ينكود": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.encode",
    "سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ينكود_باتش": "slm_trainer.tokenizer.tokenizer.SLMTokenizer.encode_batch",
    "سلم_ترينير_موديل_اتينتيون_مولتي_رأس_كاوسال_اتينتيون": "slm_trainer.model.attention.MultiHeadCausalAttention",
    "سلم_ترينير_موديل_اتينتيون_مولتي_رأس_كاوسال_اتينتيون_فوروارد": "slm_trainer.model.attention.MultiHeadCausalAttention.forward",
    "سلم_ترينير_موديل_ترانسفورمير_ترانسفورمير_بلوك": "slm_trainer.model.transformer.TransformerBlock",
    "سلم_ترينير_موديل_ترانسفورمير_ترانسفورمير_بلوك_فوروارد": "slm_trainer.model.transformer.TransformerBlock.forward",
    "سلم_ترينير_موديل_ترانسفورمير_فيد_فوروارد": "slm_trainer.model.transformer.FeedForward",
    "سلم_ترينير_موديل_ترانسفورمير_فيد_فوروارد_فوروارد": "slm_trainer.model.transformer.FeedForward.forward",
    "سلم_ترينير_موديل_جبت_GPT_موديل": "slm_trainer.model.gpt.GPTModel",
    "سلم_ترينير_موديل_جبت_GPT_موديل_جلب_نوم_بارامس": "slm_trainer.model.gpt.GPTModel.get_num_params",
    "سلم_ترينير_موديل_جبت_GPT_موديل_جينيرات": "slm_trainer.model.gpt.GPTModel.generate",
    "سلم_ترينير_موديل_جبت_GPT_موديل_فوروارد": "slm_trainer.model.gpt.GPTModel.forward",
    "سلم_ترينير_موديل_يمبيدينجس_بوسيتيونال_يمبيدينج": "slm_trainer.model.embeddings.PositionalEmbedding",
    "سلم_ترينير_موديل_يمبيدينجس_بوسيتيونال_يمبيدينج_فوروارد": "slm_trainer.model.embeddings.PositionalEmbedding.forward",
    "سلم_ترينير_موديل_يمبيدينجس_توكين_يمبيدينج": "slm_trainer.model.embeddings.TokenEmbedding",
    "سلم_ترينير_موديل_يمبيدينجس_توكين_يمبيدينج_فوروارد": "slm_trainer.model.embeddings.TokenEmbedding.forward",
    "سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج": "slm_trainer.model.embeddings.CombinedEmbedding",
    "سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج_جلب_توكين_يمبيدينج_ويغت": "slm_trainer.model.embeddings.CombinedEmbedding.get_token_embedding_weight",
    "سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج_فوروارد": "slm_trainer.model.embeddings.CombinedEmbedding.forward",
    "سلم_ترينير_وتيلس_تسجيل_سيتوب_لوجير": "slm_trainer.utils.logging.setup_logger",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير": "slm_trainer.utils.logging.MetricsTracker",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_جلب_كل_افيراجيس": "slm_trainer.utils.logging.MetricsTracker.get_all_averages",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_جلب_متوسط": "slm_trainer.utils.logging.MetricsTracker.get_average",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_حدّث": "slm_trainer.utils.logging.MetricsTracker.update",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_ريسيت": "slm_trainer.utils.logging.MetricsTracker.reset",
    "سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_ريسيت_متري": "slm_trainer.utils.logging.MetricsTracker.reset_metric",
    "سلم_ترينير_وتيلس_تشيكبوينت_جلب_لاتيست_تشيكبوينت": "slm_trainer.utils.checkpoint.get_latest_checkpoint",
    "سلم_ترينير_وتيلس_تشيكبوينت_حمّل_إعداد": "slm_trainer.utils.checkpoint.load_config",
    "سلم_ترينير_وتيلس_تشيكبوينت_حمّل_تشيكبوينت": "slm_trainer.utils.checkpoint.load_checkpoint",
    "سلم_ترينير_وتيلس_تشيكبوينت_ساف_إعداد": "slm_trainer.utils.checkpoint.save_config",
    "سلم_ترينير_وتيلس_تشيكبوينت_ساف_تشيكبوينت": "slm_trainer.utils.checkpoint.save_checkpoint",
    "سلم_ترينير_وتيلس_تشيكبوينت_كلينوب_ولد_تشيكبوينتس": "slm_trainer.utils.checkpoint.cleanup_old_checkpoints",
    "سلم_ترينير_وتيلس_ديفيك_برينت_ديفيك_معلومات": "slm_trainer.utils.device.print_device_info",
    "سلم_ترينير_وتيلس_ديفيك_جلب_ديفيك": "slm_trainer.utils.device.get_device",
    "سلم_ترينير_وتيلس_ديفيك_جلب_ديفيك_معلومات": "slm_trainer.utils.device.get_device_info",
    "سلم_ترينير_وتيلس_ديفيك_موف_إلى_ديفيك": "slm_trainer.utils.device.move_to_device",
    "سلم_ترينير_وتيلس_ديفيك_هل_كودا_افيلابل": "slm_trainer.utils.device.is_cuda_available",
    "سلم_ترينير_وتيلس_ديفيك_يمبتي_ذاكرة_مؤقتة": "slm_trainer.utils.device.empty_cache",
}

SLM_TRAINER_CONSTS = {
}

IMPORT_MODULES = ['slm_trainer', 'slm_trainer.config.model_configs', 'slm_trainer.config.training_configs', 'slm_trainer.model.attention', 'slm_trainer.model.embeddings', 'slm_trainer.model.gpt', 'slm_trainer.model.transformer', 'slm_trainer.tokenizer.tokenizer', 'slm_trainer.tokenizer.trainer', 'slm_trainer.trainer', 'slm_trainer.training.callbacks', 'slm_trainer.training.dataset', 'slm_trainer.training.trainer_engine', 'slm_trainer.utils.checkpoint', 'slm_trainer.utils.device', 'slm_trainer.utils.logging']
IMPORT_CHECK = r"(?<![\w.])(?:slm_trainer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLM_TRAINER_HELP = [
    "# slm_trainer - مكتبة slm_trainer للغة APL",
]

_SLM_TRAINER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slm_trainer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLM_TRAINER_CONSTS:
        return SLM_TRAINER_CONSTS[word]
    if word in SLM_TRAINER_FUNCS:
        return SLM_TRAINER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLM_TRAINER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLM_TRAINER_TOKEN.sub(_slm_trainer_replace, text)
