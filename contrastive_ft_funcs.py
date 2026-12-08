"""مولّد تلقائياً — مكتبة contrastive_ft لـ APL.

مكتبة craft للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية craft، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTRASTIVE_FT_FUNCS = {
    "كرافت_إعداد_CRAFT_إعداد_ميكسين": "craft.config.CRAFTConfigMixin",
    "كرافت_إعداد_اوتو_كونفيجور": "craft.config.auto_configure",
    "كرافت_إعداد_جلب_بريسيت": "craft.config.get_preset",
    "كرافت_إعداد_كرافتبو_إعداد": "craft.config.CRAFTPPOConfig",
    "كرافت_إعداد_كرافتبو_إعداد_اوتو": "craft.config.CRAFTPPOConfig.auto",
    "كرافت_إعداد_كرافتبو_إعداد_فروم_بريسيت": "craft.config.CRAFTPPOConfig.from_preset",
    "كرافت_إعداد_كرافتجربو_إعداد": "craft.config.CRAFTGRPOConfig",
    "كرافت_إعداد_كرافتجربو_إعداد_اوتو": "craft.config.CRAFTGRPOConfig.auto",
    "كرافت_إعداد_كرافتجربو_إعداد_فروم_بريسيت": "craft.config.CRAFTGRPOConfig.from_preset",
    "كرافت_إعداد_كرافتدبو_إعداد": "craft.config.CRAFTDPOConfig",
    "كرافت_إعداد_كرافتدبو_إعداد_اوتو": "craft.config.CRAFTDPOConfig.auto",
    "كرافت_إعداد_كرافتدبو_إعداد_فروم_بريسيت": "craft.config.CRAFTDPOConfig.from_preset",
    "كرافت_إعداد_كرافتسفت_إعداد": "craft.config.CRAFTSFTConfig",
    "كرافت_إعداد_كرافتسفت_إعداد_اوتو": "craft.config.CRAFTSFTConfig.auto",
    "كرافت_إعداد_كرافتسفت_إعداد_فروم_بريسيت": "craft.config.CRAFTSFTConfig.from_preset",
    "كرافت_إعداد_كرافتوربو_إعداد": "craft.config.CRAFTORPOConfig",
    "كرافت_إعداد_كرافتوربو_إعداد_اوتو": "craft.config.CRAFTORPOConfig.auto",
    "كرافت_إعداد_كرافتوربو_إعداد_فروم_بريسيت": "craft.config.CRAFTORPOConfig.from_preset",
    "كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور": "craft.accumulator.CRAFTGradientAccumulator",
    "كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_حدّث_باتش_كاونتس": "craft.accumulator.CRAFTGradientAccumulator.update_batch_counts",
    "كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_سكال_سفت_لوس": "craft.accumulator.CRAFTGradientAccumulator.scale_sft_loss",
    "كرافت_اكومولاتور_CRAFT_جرادينت_اكومولاتور_سكال_كونتراستيف_لوس": "craft.accumulator.CRAFTGradientAccumulator.scale_contrastive_loss",
    "كرافت_اكومولاتور_اكومولاتيون_سكاليس": "craft.accumulator.AccumulationScales",
    "كرافت_اكومولاتور_كومبوت_باتش_ديستريبوتيون": "craft.accumulator.compute_batch_distribution",
    "كرافت_بيانات_CRAFT_داتاسيت_بوندل": "craft.data.CRAFTDatasetBundle",
    "كرافت_بيانات_CRAFT_كولاتور": "craft.data.CRAFTCollator",
    "كرافت_بيانات_CRAFT_ميكسيد_بيانات_لودير": "craft.data.CRAFTMixedDataLoader",
    "كرافت_بيانات_ماك_كرافت_داتاسيتس": "craft.data.make_craft_datasets",
    "كرافت_ترينيرس_CRAFT_ترينير_ميكسين": "craft.trainers.CRAFTTrainerMixin",
    "كرافت_ترينيرس_CRAFT_ترينير_ميكسين_جلب_ترين_داتالودير": "craft.trainers.CRAFTTrainerMixin.get_train_dataloader",
    "كرافت_ترينيرس_CRAFT_ترينير_ميكسين_سجل": "craft.trainers.CRAFTTrainerMixin.log",
    "كرافت_ترينيرس_CRAFT_ترينير_ميكسين_كومبوت_لوس": "craft.trainers.CRAFTTrainerMixin.compute_loss",
    "كرافت_ترينيرس_كرافتبو_ترينير": "craft.trainers.CRAFTPPOTrainer",
    "كرافت_ترينيرس_كرافتجربو_ترينير": "craft.trainers.CRAFTGRPOTrainer",
    "كرافت_ترينيرس_كرافتدبو_ترينير": "craft.trainers.CRAFTDPOTrainer",
    "كرافت_ترينيرس_كرافتسفت_ترينير": "craft.trainers.CRAFTSFTTrainer",
    "كرافت_ترينيرس_كرافتوربو_ترينير": "craft.trainers.CRAFTORPOTrainer",
    "كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_إعداد": "craft.gradcache.GradCacheConfig",
    "كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_كونتراستيف_لوس": "craft.gradcache.GradCacheContrastiveLoss",
    "كرافت_جرادكاتش_جراد_ذاكرة_مؤقتة_كونتراستيف_لوس_فوروارد": "craft.gradcache.GradCacheContrastiveLoss.forward",
    "كرافت_جرادكاتش_كومبوت_ينفونك_ويث_نيجاتيفيس": "craft.gradcache.compute_infonce_with_negatives",
    "كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك": "craft.gradcache.CachedEmbeddingBank",
    "كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_امسح": "craft.gradcache.CachedEmbeddingBank.clear",
    "كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_جلب_نيجاتيفيس": "craft.gradcache.CachedEmbeddingBank.get_negatives",
    "كرافت_جرادكاتش_مخزّن_يمبيدينج_بانك_ينكويوي": "craft.gradcache.CachedEmbeddingBank.enqueue",
    "كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير": "craft.gradient_balancing.PCGradBalancer",
    "كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير_بروجيكت_كونفليكتينج_جرادينتس": "craft.gradient_balancing.PCGradBalancer.project_conflicting_gradients",
    "كرافت_جرادينت_بالانسينج_PC_جراد_بالانسير_كومبوت_ويغتس": "craft.gradient_balancing.PCGradBalancer.compute_weights",
    "كرافت_جرادينت_بالانسينج_إنشاء_جرادينت_بالانسير": "craft.gradient_balancing.create_gradient_balancer",
    "كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير": "craft.gradient_balancing.GradNormBalancer",
    "كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_باراميتيرس": "craft.gradient_balancing.GradNormBalancer.parameters",
    "كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_كومبوت_جرادنورم_لوس": "craft.gradient_balancing.GradNormBalancer.compute_gradnorm_loss",
    "كرافت_جرادينت_بالانسينج_جراد_نورم_بالانسير_كومبوت_ويغتس": "craft.gradient_balancing.GradNormBalancer.compute_weights",
    "كرافت_جرادينت_بالانسينج_جرادينت_بالانسير": "craft.gradient_balancing.GradientBalancer",
    "كرافت_جرادينت_بالانسينج_جرادينت_بالانسير_ستيب": "craft.gradient_balancing.GradientBalancer.step",
    "كرافت_جرادينت_بالانسينج_جرادينت_بالانسير_كومبوت_ويغتس": "craft.gradient_balancing.GradientBalancer.compute_weights",
    "كرافت_جرادينت_بالانسينج_لوس_سكال_بالانسير": "craft.gradient_balancing.LossScaleBalancer",
    "كرافت_جرادينت_بالانسينج_لوس_سكال_بالانسير_كومبوت_ويغتس": "craft.gradient_balancing.LossScaleBalancer.compute_weights",
    "كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير": "craft.gradient_balancing.UncertaintyWeightingBalancer",
    "كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_باراميتيرس": "craft.gradient_balancing.UncertaintyWeightingBalancer.parameters",
    "كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_جلب_ريجولاريزاتيون_لوس": "craft.gradient_balancing.UncertaintyWeightingBalancer.get_regularization_loss",
    "كرافت_جرادينت_بالانسينج_ونسيرتينتي_ويغتينج_بالانسير_كومبوت_ويغتس": "craft.gradient_balancing.UncertaintyWeightingBalancer.compute_weights",
    "كرافت_لوسيس_CRAFT_لوس_اوتبوتس": "craft.losses.CRAFTLossOutputs",
    "كرافت_لوسيس_بروجيكتيون_رأس": "craft.losses.ProjectionHead",
    "كرافت_لوسيس_بروجيكتيون_رأس_فوروارد": "craft.losses.ProjectionHead.forward",
    "كرافت_لوسيس_بول_هيدين_ستاتيس": "craft.losses.pool_hidden_states",
    "كرافت_لوسيس_كومبين_كرافت_لوسيس": "craft.losses.combine_craft_losses",
    "كرافت_لوسيس_معلومات_NCE_لوس": "craft.losses.InfoNCELoss",
    "كرافت_لوسيس_معلومات_NCE_لوس_فوروارد": "craft.losses.InfoNCELoss.forward",
    "كرافت_لوسيس_معلومات_NCE_لوس_فوروارد_فروم_بوليد": "craft.losses.InfoNCELoss.forward_from_pooled",
    "كرافت_ميتريكس_حدّث_ريبريسينتاتيون_ريفيرينك": "craft.metrics.update_representation_reference",
    "كرافت_ميتريكس_كومبوت_ريبريسينتاتيون_كونسيستينسي": "craft.metrics.compute_representation_consistency",
    "كرافت_ميتريكس_كومبوت_كونتراستيف_اكوراسي": "craft.metrics.compute_contrastive_accuracy",
    "كرافت_هوكس_آخر_هيدين_حالة_هوك": "craft.hooks.LastHiddenStateHook",
    "كرافت_هوكس_آخر_هيدين_حالة_هوك_احذف": "craft.hooks.LastHiddenStateHook.remove",
    "كرافت_هوكس_آخر_هيدين_حالة_هوك_امسح": "craft.hooks.LastHiddenStateHook.clear",
    "كرافت_هوكس_آخر_هيدين_حالة_هوك_جلب": "craft.hooks.LastHiddenStateHook.get",
    "كرافت_هوكس_آخر_هيدين_حالة_هوك_جلب_وبتيونال": "craft.hooks.LastHiddenStateHook.get_optional",
    "كرافت_هوكس_جرادينت_كاتشينج_هوك": "craft.hooks.GradientCachingHook",
    "كرافت_هوكس_جرادينت_كاتشينج_هوك_احذف": "craft.hooks.GradientCachingHook.remove",
    "كرافت_هوكس_جرادينت_كاتشينج_هوك_امسح": "craft.hooks.GradientCachingHook.clear",
    "كرافت_هوكس_جرادينت_كاتشينج_هوك_جلب_اكتيفاتيونس": "craft.hooks.GradientCachingHook.get_activations",
    "كرافت_هوكس_جرادينت_كاتشينج_هوك_ريجيستير": "craft.hooks.GradientCachingHook.register",
    "كرافت_هوكس_جلب_باكبون": "craft.hooks.get_backbone",
}

CONTRASTIVE_FT_CONSTS = {
    "كرافت_إعداد_TYPE_تشيكينج": "craft.config.TYPE_CHECKING",
}

IMPORT_MODULES = ['craft', 'craft.accumulator', 'craft.config', 'craft.data', 'craft.gradcache', 'craft.gradient_balancing', 'craft.hooks', 'craft.losses', 'craft.metrics', 'craft.trainers']
IMPORT_CHECK = r"(?<![\w.])(?:craft)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTRASTIVE_FT_HELP = [
    "# contrastive_ft - مكتبة craft للغة APL",
]

_CONTRASTIVE_FT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contrastive_ft_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTRASTIVE_FT_CONSTS:
        return CONTRASTIVE_FT_CONSTS[word]
    if word in CONTRASTIVE_FT_FUNCS:
        return CONTRASTIVE_FT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTRASTIVE_FT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTRASTIVE_FT_TOKEN.sub(_contrastive_ft_replace, text)
