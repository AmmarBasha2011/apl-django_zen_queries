"""مولّد تلقائياً — مكتبة django_zen_queries لـ APL.

مكتبة zen_queries للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zen_queries، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ZEN_QUERIES_FUNCS = {
    "زين_كويريس_تيمبلات_ريسبونس_تيمبلات_ريسبونس": "zen_queries.template_response.TemplateResponse",
    "زين_كويريس_تيمبلات_ريسبونس_ريندير_ميكسين": "zen_queries.template_response.RenderMixin",
    "زين_كويريس_تيمبلات_ريسبونس_ريندير_ميكسين_ريندير": "zen_queries.template_response.RenderMixin.render",
    "زين_كويريس_تيمبلات_ريسبونس_سيمبل_تيمبلات_ريسبونس": "zen_queries.template_response.SimpleTemplateResponse",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_دانجيراوسلي_ينابليد": "zen_queries.templatetags.zen_queries.queries_dangerously_enabled",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_دانجيراوسلي_ينابليد_نود": "zen_queries.templatetags.zen_queries.QueriesDangerouslyEnabledNode",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_دانجيراوسلي_ينابليد_نود_ريندير": "zen_queries.templatetags.zen_queries.QueriesDangerouslyEnabledNode.render",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_ديسابليد": "zen_queries.templatetags.zen_queries.queries_disabled",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_ديسابليد_نود": "zen_queries.templatetags.zen_queries.QueriesDisabledNode",
    "زين_كويريس_تيمبلاتيتاجس_زين_كويريس_كويريس_ديسابليد_نود_ريندير": "zen_queries.templatetags.zen_queries.QueriesDisabledNode.render",
    "زين_كويريس_ديكوراتورس_كويريس_دانجيراوسلي_ينابليد": "zen_queries.decorators.queries_dangerously_enabled",
    "زين_كويريس_ديكوراتورس_كويريس_ديسابليد": "zen_queries.decorators.queries_disabled",
    "زين_كويريس_ديكوراتورس_كويريس_ديسابليد_خطأ": "zen_queries.decorators.QueriesDisabledError",
    "زين_كويريس_ريست_فراميورك_ديسابل_سيرياليزير_كويريس": "zen_queries.rest_framework.disable_serializer_queries",
    "زين_كويريس_ريست_فراميورك_كويريس_ديسابليد_سيرياليزير_ميكسين": "zen_queries.rest_framework.QueriesDisabledSerializerMixin",
    "زين_كويريس_ريست_فراميورك_كويريس_ديسابليد_سيرياليزير_ميكسين_كثير_ينيت": "zen_queries.rest_framework.QueriesDisabledSerializerMixin.many_init",
    "زين_كويريس_ريست_فراميورك_كويريس_ديسابليد_عرض_ميكسين": "zen_queries.rest_framework.QueriesDisabledViewMixin",
    "زين_كويريس_ريست_فراميورك_كويريس_ديسابليد_عرض_ميكسين_جلب_سيرياليزير": "zen_queries.rest_framework.QueriesDisabledViewMixin.get_serializer",
    "زين_كويريس_وتيلس_فيتش": "zen_queries.utils.fetch",
}

DJANGO_ZEN_QUERIES_CONSTS = {
}

IMPORT_MODULES = ['zen_queries', 'zen_queries.decorators', 'zen_queries.render', 'zen_queries.rest_framework', 'zen_queries.template_response', 'zen_queries.templatetags.zen_queries', 'zen_queries.utils']
IMPORT_CHECK = r"(?<![\w.])(?:zen_queries)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ZEN_QUERIES_HELP = [
    "# django_zen_queries - مكتبة zen_queries للغة APL",
]

_DJANGO_ZEN_QUERIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_zen_queries_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ZEN_QUERIES_CONSTS:
        return DJANGO_ZEN_QUERIES_CONSTS[word]
    if word in DJANGO_ZEN_QUERIES_FUNCS:
        return DJANGO_ZEN_QUERIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ZEN_QUERIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ZEN_QUERIES_TOKEN.sub(_django_zen_queries_replace, text)
