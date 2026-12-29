Last updated: 2026-12-08

# مكتبة contrastive_ft للغة APL

مكتبة craft للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `craft`.

## التثبيت

```
عمار مكتبة تحميل contrastive_ft
```

أو من داخل مشروعك:

```apl
استورد craft
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `craft`، فلازم تكون متسطبة:

```
pip install contrastive-ft
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 84، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرافت_إعداد_CRAFT_إعداد_ميكسين` | `craft.config.CRAFTConfigMixin` | دالة |
| `كرافت_إعداد_اوتو_كونفيجور` | `craft.config.auto_configure` | دالة |
| `كرافت_إعداد_جلب_بريسيت` | `craft.config.get_preset` | دالة |
| `كرافت_إعداد_كرافتبو_إعداد` | `craft.config.CRAFTPPOConfig` | دالة |
| `كرافت_إعداد_كرافتبو_إعداد_اوتو` | `craft.config.CRAFTPPOConfig.auto` | دالة |
| `كرافت_إعداد_كرافتبو_إعداد_فروم_بريسيت` | `craft.config.CRAFTPPOConfig.from_preset` | دالة |
| `كرافت_إعداد_كرافتجربو_إعداد` | `craft.config.CRAFTGRPOConfig` | دالة |
| `كرافت_إعداد_كرافتجربو_إعداد_اوتو` | `craft.config.CRAFTGRPOConfig.auto` | دالة |
| `كرافت_إعداد_كرافتجربو_إعداد_فروم_بريسيت` | `craft.config.CRAFTGRPOConfig.from_preset` | دالة |
| `كرافت_إعداد_كرافتدبو_إعداد` | `craft.config.CRAFTDPOConfig` | دالة |
| `كرافت_إعداد_كرافتدبو_إعداد_اوتو` | `craft.config.CRAFTDPOConfig.auto` | دالة |
| `كرافت_إعداد_كرافتدبو_إعداد_فروم_بريسيت` | `craft.config.CRAFTDPOConfig.from_preset` | دالة |
| `كرافت_إعداد_كرافتسفت_إعداد` | `craft.config.CRAFTSFTConfig` | دالة |
| `كرافت_إعداد_كرافتسفت_إعداد_اوتو` | `craft.config.CRAFTSFTConfig.auto` | دالة |
| `كرافت_إعداد_كرافتسفت_إعداد_فروم_بريسيت` | `craft.config.CRAFTSFTConfig.from_preset` | دالة |
| `كرافت_إعداد_كرافتوربو_إعداد` | `craft.config.CRAFTORPOConfig` | دالة |
| `كرافت_إعداد_كرافتوربو_إعداد_اوتو` | `craft.config.CRAFTORPOConfig.auto` | دالة |
| `كرافت_إعداد_كرافتوربو_إعداد_فروم_بريسيت` | `craft.config.CRAFTORPOConfig.from_preset` | دالة |
| `كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور` | `craft.accumulator.CRAFTGradientAccumulator` | دالة |
| `كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_حدّث_باتش_كاونتس` | `craft.accumulator.CRAFTGradientAccumulator.update_batch_counts` | دالة |
| `كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_سكال_سفت_لوس` | `craft.accumulator.CRAFTGradientAccumulator.scale_sft_loss` | دالة |
| `كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_سكال_كونتراستيف_لوس` | `craft.accumulator.CRAFTGradientAccumulator.scale_contrastive_loss` | دالة |
| `كرافت_اكومولاتور_اكومولاتيون_سكاليس` | `craft.accumulator.AccumulationScales` | دالة |
| `كرافت_اكومولاتور_كومبوت_باتش_ديستريبوتيون` | `craft.accumulator.compute_batch_distribution` | دالة |
| `كرافت_بيانات_CRAFT_داتاسيت_بوندل` | `craft.data.CRAFTDatasetBundle` | دالة |
| `كرافت_بيانات_CRAFT_كولاتور` | `craft.data.CRAFTCollator` | دالة |
| `كرافت_بيانات_CRAFT_ميكسيد_بيانات_لودير` | `craft.data.CRAFTMixedDataLoader` | دالة |
| `كرافت_بيانات_ماك_كرافت_داتاسيتس` | `craft.data.make_craft_datasets` | دالة |
| `كرافت_ترينيرس_CRAFT_ترينير_ميكسين` | `craft.trainers.CRAFTTrainerMixin` | دالة |
| `كرافت_ترينيرس_CRAFT_ترينير_ميكسين_جلب_ترين_داتالودير` | `craft.trainers.CRAFTTrainerMixin.get_train_dataloader` | دالة |
| `كرافت_ترينيرس_CRAFT_ترينير_ميكسين_سجل` | `craft.trainers.CRAFTTrainerMixin.log` | دالة |
| `كرافت_ترينيرس_CRAFT_ترينير_ميكسين_كومبوت_لوس` | `craft.trainers.CRAFTTrainerMixin.compute_loss` | دالة |
| `كرافت_ترينيرس_كرافتبو_ترينير` | `craft.trainers.CRAFTPPOTrainer` | دالة |
| `كرافت_ترينيرس_كرافتجربو_ترينير` | `craft.trainers.CRAFTGRPOTrainer` | دالة |
| `كرافت_ترينيرس_كرافتدبو_ترينير` | `craft.trainers.CRAFTDPOTrainer` | دالة |
| `كرافت_ترينيرس_كرافتسفت_ترينير` | `craft.trainers.CRAFTSFTTrainer` | دالة |
| `كرافت_ترينيرس_كرافتوربو_ترينير` | `craft.trainers.CRAFTORPOTrainer` | دالة |
| `كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_إعداد` | `craft.gradcache.GradCacheConfig` | دالة |
| `كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_كونتراستيف_لوس` | `craft.gradcache.GradCacheContrastiveLoss` | دالة |
| `كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_كونتراستيف_لوس_فوروارد` | `craft.gradcache.GradCacheContrastiveLoss.forward` | دالة |
| `كرافت_جرادكاتش_كومبوت_ينفونك_ويث_نيجاتيفيس` | `craft.gradcache.compute_infonce_with_negatives` | دالة |
| `كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك` | `craft.gradcache.CachedEmbeddingBank` | دالة |
| `كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_امسح` | `craft.gradcache.CachedEmbeddingBank.clear` | دالة |
| `كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_جلب_نيجاتيفيس` | `craft.gradcache.CachedEmbeddingBank.get_negatives` | دالة |
| `كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_ينكويوي` | `craft.gradcache.CachedEmbeddingBank.enqueue` | دالة |
| `كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير` | `craft.gradient_balancing.PCGradBalancer` | دالة |
| `كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير_بروجيكت_كونفليكتينج_جرادينتس` | `craft.gradient_balancing.PCGradBalancer.project_conflicting_gradients` | دالة |
| `كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير_كومبوت_ويغتس` | `craft.gradient_balancing.PCGradBalancer.compute_weights` | دالة |
| `كرافت_جرادينت_بالانسينج_إنشاء_جرادينت_بالانسير` | `craft.gradient_balancing.create_gradient_balancer` | دالة |
| `كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير` | `craft.gradient_balancing.GradNormBalancer` | دالة |
| `كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_باراميتيرس` | `craft.gradient_balancing.GradNormBalancer.parameters` | دالة |
| `كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_كومبوت_جرادنورم_لوس` | `craft.gradient_balancing.GradNormBalancer.compute_gradnorm_loss` | دالة |
| `كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_كومبوت_ويغتس` | `craft.gradient_balancing.GradNormBalancer.compute_weights` | دالة |
| `كرافت_جرادينت_بالانسينج_جرادينت_بالانسير` | `craft.gradient_balancing.GradientBalancer` | دالة |
| `كرافت_جرادينت_بالانسينج_جرادينت_بالانسير_ستيب` | `craft.gradient_balancing.GradientBalancer.step` | دالة |
| `كرافت_جرادينت_بالانسينج_جرادينت_بالانسير_كومبوت_ويغتس` | `craft.gradient_balancing.GradientBalancer.compute_weights` | دالة |
| `كرافت_جرادينت_بالانسينج_لوس_سكال_بالانسير` | `craft.gradient_balancing.LossScaleBalancer` | دالة |
| `كرافت_جرادينت_بالانسينج_لوس_سكال_بالانسير_كومبوت_ويغتس` | `craft.gradient_balancing.LossScaleBalancer.compute_weights` | دالة |
| `كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير` | `craft.gradient_balancing.UncertaintyWeightingBalancer` | دالة |
| `كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_باراميتيرس` | `craft.gradient_balancing.UncertaintyWeightingBalancer.parameters` | دالة |
| `كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_جلب_ريجولاريزاتيون_لوس` | `craft.gradient_balancing.UncertaintyWeightingBalancer.get_regularization_loss` | دالة |
| `كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_كومبوت_ويغتس` | `craft.gradient_balancing.UncertaintyWeightingBalancer.compute_weights` | دالة |
| `كرافت_لوسيس_CRAFT_لوس_اوتبوتس` | `craft.losses.CRAFTLossOutputs` | دالة |
| `كرافت_لوسيس_بروجيكتيون_رأس` | `craft.losses.ProjectionHead` | دالة |
| `كرافت_لوسيس_بروجيكتيون_رأس_فوروارد` | `craft.losses.ProjectionHead.forward` | دالة |
| `كرافت_لوسيس_بول_هيدين_ستاتيس` | `craft.losses.pool_hidden_states` | دالة |
| `كرافت_لوسيس_كومبين_كرافت_لوسيس` | `craft.losses.combine_craft_losses` | دالة |
| `كرافت_لوسيس_معلومات_NCE_لوس` | `craft.losses.InfoNCELoss` | دالة |
| `كرافت_لوسيس_معلومات_NCE_لوس_فوروارد` | `craft.losses.InfoNCELoss.forward` | دالة |
| `كرافت_لوسيس_معلومات_NCE_لوس_فوروارد_فروم_بوليد` | `craft.losses.InfoNCELoss.forward_from_pooled` | دالة |
| `كرافت_ميتريكس_حدّث_ريبريسينتاتيون_ريفيرينك` | `craft.metrics.update_representation_reference` | دالة |
| `كرافت_ميتريكس_كومبوت_ريبريسينتاتيون_كونسيستينسي` | `craft.metrics.compute_representation_consistency` | دالة |
| `كرافت_ميتريكس_كومبوت_كونتراستيف_اكوراسي` | `craft.metrics.compute_contrastive_accuracy` | دالة |
| `كرافت_هوكس_آخر_هيدين_حالة_هوك` | `craft.hooks.LastHiddenStateHook` | دالة |
| `كرافت_هوكس_آخر_هيدين_حالة_هوك_احذف` | `craft.hooks.LastHiddenStateHook.remove` | دالة |
| `كرافت_هوكس_آخر_هيدين_حالة_هوك_امسح` | `craft.hooks.LastHiddenStateHook.clear` | دالة |
| `كرافت_هوكس_آخر_هيدين_حالة_هوك_جلب` | `craft.hooks.LastHiddenStateHook.get` | دالة |
| `كرافت_هوكس_آخر_هيدين_حالة_هوك_جلب_وبتيونال` | `craft.hooks.LastHiddenStateHook.get_optional` | دالة |
| `كرافت_هوكس_جرادينت_كاتشينج_هوك` | `craft.hooks.GradientCachingHook` | دالة |
| `كرافت_هوكس_جرادينت_كاتشينج_هوك_احذف` | `craft.hooks.GradientCachingHook.remove` | دالة |
| `كرافت_هوكس_جرادينت_كاتشينج_هوك_امسح` | `craft.hooks.GradientCachingHook.clear` | دالة |
| `كرافت_هوكس_جرادينت_كاتشينج_هوك_جلب_اكتيفاتيونس` | `craft.hooks.GradientCachingHook.get_activations` | دالة |
| `كرافت_هوكس_جرادينت_كاتشينج_هوك_ريجيستير` | `craft.hooks.GradientCachingHook.register` | دالة |
| `كرافت_هوكس_جلب_باكبون` | `craft.hooks.get_backbone` | دالة |
| `كرافت_إعداد_TYPE_تشيكينج` | `craft.config.TYPE_CHECKING` | ثابت |
