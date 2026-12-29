Last updated: 2026-12-08

# مكتبة slm_trainer للغة APL

مكتبة slm_trainer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `slm_trainer`.

## التثبيت

```
عمار مكتبة تحميل slm_trainer
```

أو من داخل مشروعك:

```apl
استورد slm_trainer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `slm_trainer`، فلازم تكون متسطبة:

```
pip install slm-trainer
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 95، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سلم_ترينير_إعداد_ترينينج_كونفيجس_ترينينج_إعداد` | `slm_trainer.config.training_configs.TrainingConfig` | دالة |
| `سلم_ترينير_إعداد_ترينينج_كونفيجس_ترينينج_إعداد_يفيكتيف_باتش_حجم` | `slm_trainer.config.training_configs.TrainingConfig.effective_batch_size` | دالة |
| `سلم_ترينير_إعداد_ترينينج_كونفيجس_جلب_ترينينج_إعداد` | `slm_trainer.config.training_configs.get_training_config` | دالة |
| `سلم_ترينير_إعداد_موديل_كونفيجس_جلب_موديل_إعداد` | `slm_trainer.config.model_configs.get_model_config` | دالة |
| `سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد` | `slm_trainer.config.model_configs.ModelConfig` | دالة |
| `سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد_إجمالي_بارامس` | `slm_trainer.config.model_configs.ModelConfig.total_params` | دالة |
| `سلم_ترينير_إعداد_موديل_كونفيجس_موديل_إعداد_إجمالي_بارامس_ميليونس` | `slm_trainer.config.model_configs.ModelConfig.total_params_millions` | دالة |
| `سلم_ترينير_ترينير_SLM_ترينير` | `slm_trainer.trainer.SLMTrainer` | دالة |
| `سلم_ترينير_ترينير_SLM_ترينير_ترين` | `slm_trainer.trainer.SLMTrainer.train` | دالة |
| `سلم_ترينير_ترينير_SLM_ترينير_جينيرات` | `slm_trainer.trainer.SLMTrainer.generate` | دالة |
| `سلم_ترينير_ترينير_SLM_ترينير_حمّل` | `slm_trainer.trainer.SLMTrainer.load` | دالة |
| `سلم_ترينير_ترينير_SLM_ترينير_ساف` | `slm_trainer.trainer.SLMTrainer.save` | دالة |
| `سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين` | `slm_trainer.training.trainer_engine.TrainingEngine` | دالة |
| `سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين` | `slm_trainer.training.trainer_engine.TrainingEngine.train` | دالة |
| `سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين_ستيب` | `slm_trainer.training.trainer_engine.TrainingEngine.train_step` | دالة |
| `سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_ترين_يبوتش` | `slm_trainer.training.trainer_engine.TrainingEngine.train_epoch` | دالة |
| `سلم_ترينير_ترينينج_ترينير_ينجين_ترينينج_ينجين_يفالوات` | `slm_trainer.training.trainer_engine.TrainingEngine.evaluate` | دالة |
| `سلم_ترينير_ترينينج_داتاسيت_بيانات_كولاتور` | `slm_trainer.training.dataset.DataCollator` | دالة |
| `سلم_ترينير_ترينينج_داتاسيت_قسّم_داتاسيت` | `slm_trainer.training.dataset.split_dataset` | دالة |
| `سلم_ترينير_ترينينج_داتاسيت_نص_داتاسيت` | `slm_trainer.training.dataset.TextDataset` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء` | `slm_trainer.training.callbacks.ProgressCallback` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_باتش_نهاية` | `slm_trainer.training.callbacks.ProgressCallback.on_batch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_يبوتش_بداية` | `slm_trainer.training.callbacks.ProgressCallback.on_epoch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_بروجريس_رد_نداء_عند_يبوتش_نهاية` | `slm_trainer.training.callbacks.ProgressCallback.on_epoch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء` | `slm_trainer.training.callbacks.LoggingCallback` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ترين_بداية` | `slm_trainer.training.callbacks.LoggingCallback.on_train_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ترين_نهاية` | `slm_trainer.training.callbacks.LoggingCallback.on_train_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_ستيب_نهاية` | `slm_trainer.training.callbacks.LoggingCallback.on_step_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_يبوتش_بداية` | `slm_trainer.training.callbacks.LoggingCallback.on_epoch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تسجيل_رد_نداء_عند_يبوتش_نهاية` | `slm_trainer.training.callbacks.LoggingCallback.on_epoch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء` | `slm_trainer.training.callbacks.CheckpointCallback` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء_عند_ستيب_نهاية` | `slm_trainer.training.callbacks.CheckpointCallback.on_step_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_تشيكبوينت_رد_نداء_عند_يبوتش_نهاية` | `slm_trainer.training.callbacks.CheckpointCallback.on_epoch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء` | `slm_trainer.training.callbacks.Callback` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_باتش_بداية` | `slm_trainer.training.callbacks.Callback.on_batch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_باتش_نهاية` | `slm_trainer.training.callbacks.Callback.on_batch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ترين_بداية` | `slm_trainer.training.callbacks.Callback.on_train_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ترين_نهاية` | `slm_trainer.training.callbacks.Callback.on_train_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_ستيب_نهاية` | `slm_trainer.training.callbacks.Callback.on_step_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_يبوتش_بداية` | `slm_trainer.training.callbacks.Callback.on_epoch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_عند_يبوتش_نهاية` | `slm_trainer.training.callbacks.Callback.on_epoch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة` | `slm_trainer.training.callbacks.CallbackList` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_باتش_بداية` | `slm_trainer.training.callbacks.CallbackList.on_batch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_باتش_نهاية` | `slm_trainer.training.callbacks.CallbackList.on_batch_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ترين_بداية` | `slm_trainer.training.callbacks.CallbackList.on_train_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ترين_نهاية` | `slm_trainer.training.callbacks.CallbackList.on_train_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_ستيب_نهاية` | `slm_trainer.training.callbacks.CallbackList.on_step_end` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_يبوتش_بداية` | `slm_trainer.training.callbacks.CallbackList.on_epoch_begin` | دالة |
| `سلم_ترينير_ترينينج_كالباكس_رد_نداء_قائمة_عند_يبوتش_نهاية` | `slm_trainer.training.callbacks.CallbackList.on_epoch_end` | دالة |
| `سلم_ترينير_توكينيزير_ترينير_ترين_توكينيزير_فروم_نص` | `slm_trainer.tokenizer.trainer.train_tokenizer_from_text` | دالة |
| `سلم_ترينير_توكينيزير_ترينير_ترين_سينتينسيبيك_توكينيزير` | `slm_trainer.tokenizer.trainer.train_sentencepiece_tokenizer` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ترين` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.train` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_حمّل` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.load` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ديكود` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.decode` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ساف` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.save` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_فروم_بريترينيد` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.from_pretrained` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ينكود` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.encode` | دالة |
| `سلم_ترينير_توكينيزير_توكينيزير_SLM_توكينيزير_ينكود_باتش` | `slm_trainer.tokenizer.tokenizer.SLMTokenizer.encode_batch` | دالة |
| `سلم_ترينير_موديل_اتينتيون_مولتي_رأس_كاوسال_اتينتيون` | `slm_trainer.model.attention.MultiHeadCausalAttention` | دالة |
| `سلم_ترينير_موديل_اتينتيون_مولتي_رأس_كاوسال_اتينتيون_فوروارد` | `slm_trainer.model.attention.MultiHeadCausalAttention.forward` | دالة |
| `سلم_ترينير_موديل_ترانسفورمير_ترانسفورمير_بلوك` | `slm_trainer.model.transformer.TransformerBlock` | دالة |
| `سلم_ترينير_موديل_ترانسفورمير_ترانسفورمير_بلوك_فوروارد` | `slm_trainer.model.transformer.TransformerBlock.forward` | دالة |
| `سلم_ترينير_موديل_ترانسفورمير_فيد_فوروارد` | `slm_trainer.model.transformer.FeedForward` | دالة |
| `سلم_ترينير_موديل_ترانسفورمير_فيد_فوروارد_فوروارد` | `slm_trainer.model.transformer.FeedForward.forward` | دالة |
| `سلم_ترينير_موديل_جبت_GPT_موديل` | `slm_trainer.model.gpt.GPTModel` | دالة |
| `سلم_ترينير_موديل_جبت_GPT_موديل_جلب_نوم_بارامس` | `slm_trainer.model.gpt.GPTModel.get_num_params` | دالة |
| `سلم_ترينير_موديل_جبت_GPT_موديل_جينيرات` | `slm_trainer.model.gpt.GPTModel.generate` | دالة |
| `سلم_ترينير_موديل_جبت_GPT_موديل_فوروارد` | `slm_trainer.model.gpt.GPTModel.forward` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_بوسيتيونال_يمبيدينج` | `slm_trainer.model.embeddings.PositionalEmbedding` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_بوسيتيونال_يمبيدينج_فوروارد` | `slm_trainer.model.embeddings.PositionalEmbedding.forward` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_توكين_يمبيدينج` | `slm_trainer.model.embeddings.TokenEmbedding` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_توكين_يمبيدينج_فوروارد` | `slm_trainer.model.embeddings.TokenEmbedding.forward` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج` | `slm_trainer.model.embeddings.CombinedEmbedding` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج_جلب_توكين_يمبيدينج_ويغت` | `slm_trainer.model.embeddings.CombinedEmbedding.get_token_embedding_weight` | دالة |
| `سلم_ترينير_موديل_يمبيدينجس_كومبينيد_يمبيدينج_فوروارد` | `slm_trainer.model.embeddings.CombinedEmbedding.forward` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_سيتوب_لوجير` | `slm_trainer.utils.logging.setup_logger` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير` | `slm_trainer.utils.logging.MetricsTracker` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_جلب_كل_افيراجيس` | `slm_trainer.utils.logging.MetricsTracker.get_all_averages` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_جلب_متوسط` | `slm_trainer.utils.logging.MetricsTracker.get_average` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_حدّث` | `slm_trainer.utils.logging.MetricsTracker.update` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_ريسيت` | `slm_trainer.utils.logging.MetricsTracker.reset` | دالة |
| `سلم_ترينير_وتيلس_تسجيل_ميتريكس_تراكير_ريسيت_متري` | `slm_trainer.utils.logging.MetricsTracker.reset_metric` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_جلب_لاتيست_تشيكبوينت` | `slm_trainer.utils.checkpoint.get_latest_checkpoint` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_حمّل_إعداد` | `slm_trainer.utils.checkpoint.load_config` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_حمّل_تشيكبوينت` | `slm_trainer.utils.checkpoint.load_checkpoint` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_ساف_إعداد` | `slm_trainer.utils.checkpoint.save_config` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_ساف_تشيكبوينت` | `slm_trainer.utils.checkpoint.save_checkpoint` | دالة |
| `سلم_ترينير_وتيلس_تشيكبوينت_كلينوب_ولد_تشيكبوينتس` | `slm_trainer.utils.checkpoint.cleanup_old_checkpoints` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_برينت_ديفيك_معلومات` | `slm_trainer.utils.device.print_device_info` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_جلب_ديفيك` | `slm_trainer.utils.device.get_device` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_جلب_ديفيك_معلومات` | `slm_trainer.utils.device.get_device_info` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_موف_إلى_ديفيك` | `slm_trainer.utils.device.move_to_device` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_هل_كودا_افيلابل` | `slm_trainer.utils.device.is_cuda_available` | دالة |
| `سلم_ترينير_وتيلس_ديفيك_يمبتي_ذاكرة_مؤقتة` | `slm_trainer.utils.device.empty_cache` | دالة |
