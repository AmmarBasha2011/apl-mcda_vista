"""مولّد تلقائياً — مكتبة mcda_vista لـ APL.

مكتبة mcda_vista للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcda_vista، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCDA_VISTA_FUNCS = {
    "مكدا_فيستا_اب_داشبورد_مين": "mcda_vista.app.dashboard.main",
    "مكدا_فيستا_بروتوكول_بروتوكول_ريبورت": "mcda_vista.protocol.ProtocolReport",
    "مكدا_فيستا_بروتوكول_بروتوكول_ريبورت_سوماري": "mcda_vista.protocol.ProtocolReport.summary",
    "مكدا_فيستا_بروتوكول_بلوت_بروتوكول_ريبورت": "mcda_vista.protocol.plot_protocol_report",
    "مكدا_فيستا_بروتوكول_تشيك_بريفيرينك_راتيو": "mcda_vista.protocol.check_preference_ratio",
    "مكدا_فيستا_بروتوكول_تشيك_ثيرد_التيرناتيف_ستابيليتي": "mcda_vista.protocol.check_third_alternative_stability",
    "مكدا_فيستا_بروتوكول_تشيك_دومينانك": "mcda_vista.protocol.check_dominance",
    "مكدا_فيستا_بروتوكول_تشيك_دياجونال_بريفيرينك": "mcda_vista.protocol.check_diagonal_preference",
    "مكدا_فيستا_بروتوكول_تشيك_راديال_بريفيرينك": "mcda_vista.protocol.check_radial_preference",
    "مكدا_فيستا_بروتوكول_تشيك_سيلف_ينديفيرينك": "mcda_vista.protocol.check_self_indifference",
    "مكدا_فيستا_بروتوكول_تشيك_نتيجة": "mcda_vista.protocol.CheckResult",
    "مكدا_فيستا_بروتوكول_سينسيتيفيتي_رو": "mcda_vista.protocol.SensitivityRow",
    "مكدا_فيستا_بروتوكول_شغّل_بروتوكول": "mcda_vista.protocol.run_protocol",
    "مكدا_فيستا_بلوتينج_بلوت_فيستا": "mcda_vista.plotting.plot_vista",
    "مكدا_فيستا_بلوتينج_بلوت_فيستا_جريد": "mcda_vista.plotting.plot_vista_grid",
    "مكدا_فيستا_بلوتينج_بلوت_فيستا_كومباريسون": "mcda_vista.plotting.plot_vista_comparison",
    "مكدا_فيستا_بلوتينج_فيستا_كولورماب": "mcda_vista.plotting.vista_colormap",
    "مكدا_فيستا_داتاسيتس_اوجمينت_ريجولار_جريد": "mcda_vista.datasets.augment_regular_grid",
    "مكدا_فيستا_داتاسيتس_اوجمينت_عشوائي": "mcda_vista.datasets.augment_random",
    "مكدا_فيستا_ريلاتيون_ريلاتيون": "mcda_vista.relation.Relation",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_فروم_اسم": "mcda_vista.relation.Relation.from_name",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_كولور_طبّق": "mcda_vista.relation.Relation.color_map",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_توبسيس": "mcda_vista.fuzzy_utils.fuzzy_topsis",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_فيكور": "mcda_vista.fuzzy_utils.fuzzy_vikor",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_كوبراس": "mcda_vista.fuzzy_utils.fuzzy_copras",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_مورا": "mcda_vista.fuzzy_utils.fuzzy_moora",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_واسباس": "mcda_vista.fuzzy_utils.fuzzy_waspas",
    "مكدا_فيستا_فوزي_وتيلس_فوزي_يداس": "mcda_vista.fuzzy_utils.fuzzy_edas",
    "مكدا_فيستا_فوزي_وتيلس_فوزيفي_قيمة": "mcda_vista.fuzzy_utils.fuzzify_value",
    "مكدا_فيستا_فوزي_وتيلس_فوزيفي_ماتريكس": "mcda_vista.fuzzy_utils.fuzzify_matrix",
    "مكدا_فيستا_فوزي_وتيلس_فوزيفي_ويغتس": "mcda_vista.fuzzy_utils.fuzzify_weights",
    "مكدا_فيستا_قيمة_فونكتيونس_جينيرات_بريكبوينتس": "mcda_vista.value_functions.generate_breakpoints",
    "مكدا_فيستا_قيمة_فونكتيونس_جينيرات_بريكبوينتس_جين": "mcda_vista.value_functions.generate_breakpoints_gain",
    "مكدا_فيستا_قيمة_فونكتيونس_جينيرات_قيم_فروم_01": "mcda_vista.value_functions.generate_values_from_01",
    "مكدا_فيستا_قيمة_فونكتيونس_فيريفي_بريكبوينتس": "mcda_vista.value_functions.verify_breakpoints",
    "مكدا_فيستا_قيمة_فونكتيونس_وتيليتي_من_قيمة": "mcda_vista.value_functions.utility_of_value",
    "مكدا_فيستا_قيمة_فونكتيونس_ويغتيد_وتيليتي_من_قيمة": "mcda_vista.value_functions.weighted_utility_of_value",
    "مكدا_فيستا_كور_جينيرات_فيستا": "mcda_vista.core.generate_vista",
    "مكدا_فيستا_كور_فيستا_جينيراتور": "mcda_vista.core.VistaGenerator",
    "مكدا_فيستا_كور_فيستا_جينيراتور_جينيرات": "mcda_vista.core.VistaGenerator.generate",
    "مكدا_فيستا_كور_فيستا_نتيجة": "mcda_vista.core.VistaResult",
    "مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_اجريجاتيس": "mcda_vista.converters.relation_from_aggregates",
    "مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_رانكس": "mcda_vista.converters.relation_from_ranks",
    "مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_كريديبيليتيس": "mcda_vista.converters.relation_from_credibilities",
    "مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_ناميد": "mcda_vista.converters.relation_from_named",
    "مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_ناميد_نو_بمينوس": "mcda_vista.converters.relation_from_named_no_pminus",
    "مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير": "mcda_vista.methods.base.MethodAdapter",
    "مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_افتراضي_بارامس": "mcda_vista.methods.base.MethodAdapter.default_params",
    "مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_بارام_سباك": "mcda_vista.methods.base.MethodAdapter.param_space",
    "مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_يفالوات": "mcda_vista.methods.base.MethodAdapter.evaluate",
    "مكدا_فيستا_ميثودس_أساس_هاندل_بيديسيسيون_وارنينجس": "mcda_vista.methods.base.handle_pydecision_warnings",
    "مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير": "mcda_vista.methods.assess.ASSESSAdapter",
    "مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_افتراضي_بارامس": "mcda_vista.methods.assess.ASSESSAdapter.default_params",
    "مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_بارام_سباك": "mcda_vista.methods.assess.ASSESSAdapter.param_space",
    "مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_يفالوات": "mcda_vista.methods.assess.ASSESSAdapter.evaluate",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير": "mcda_vista.methods.promethee.PROMETHEEIAdapter",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_2": "mcda_vista.methods.promethee.PROMETHEEIIAdapter",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_3": "mcda_vista.methods.promethee.PROMETHEEIIIAdapter",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس": "mcda_vista.methods.promethee.PROMETHEEIAdapter.default_params",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس_2": "mcda_vista.methods.promethee.PROMETHEEIIAdapter.default_params",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس_3": "mcda_vista.methods.promethee.PROMETHEEIIIAdapter.default_params",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك": "mcda_vista.methods.promethee.PROMETHEEIAdapter.param_space",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك_2": "mcda_vista.methods.promethee.PROMETHEEIIAdapter.param_space",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك_3": "mcda_vista.methods.promethee.PROMETHEEIIIAdapter.param_space",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات": "mcda_vista.methods.promethee.PROMETHEEIAdapter.evaluate",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات_2": "mcda_vista.methods.promethee.PROMETHEEIIAdapter.evaluate",
    "مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات_3": "mcda_vista.methods.promethee.PROMETHEEIIIAdapter.evaluate",
    "مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير": "mcda_vista.methods.borda.BordaAdapter",
    "مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_افتراضي_بارامس": "mcda_vista.methods.borda.BordaAdapter.default_params",
    "مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_بارام_سباك": "mcda_vista.methods.borda.BordaAdapter.param_space",
    "مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_يفالوات": "mcda_vista.methods.borda.BordaAdapter.evaluate",
    "مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير": "mcda_vista.methods.topsis.TOPSISAdapter",
    "مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_افتراضي_بارامس": "mcda_vista.methods.topsis.TOPSISAdapter.default_params",
    "مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_بارام_سباك": "mcda_vista.methods.topsis.TOPSISAdapter.param_space",
    "مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_يفالوات": "mcda_vista.methods.topsis.TOPSISAdapter.evaluate",
    "مكدا_فيستا_ميثودس_جلب_ميثود": "mcda_vista.methods.get_method",
    "مكدا_فيستا_ميثودس_ريجيستير_ميثود": "mcda_vista.methods.register_method",
    "مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير": "mcda_vista.methods.regime.REGIMEAdapter",
    "مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_افتراضي_بارامس": "mcda_vista.methods.regime.REGIMEAdapter.default_params",
    "مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_بارام_سباك": "mcda_vista.methods.regime.REGIMEAdapter.param_space",
    "مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_يفالوات": "mcda_vista.methods.regime.REGIMEAdapter.evaluate",
    "مكدا_فيستا_ميثودس_ساو_SAW_ادابتير": "mcda_vista.methods.saw.SAWAdapter",
    "مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_افتراضي_بارامس": "mcda_vista.methods.saw.SAWAdapter.default_params",
    "مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_بارام_سباك": "mcda_vista.methods.saw.SAWAdapter.param_space",
    "مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_يفالوات": "mcda_vista.methods.saw.SAWAdapter.evaluate",
    "مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير": "mcda_vista.methods.spotis.SPOTISAdapter",
    "مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_افتراضي_بارامس": "mcda_vista.methods.spotis.SPOTISAdapter.default_params",
    "مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_بارام_سباك": "mcda_vista.methods.spotis.SPOTISAdapter.param_space",
    "مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_يفالوات": "mcda_vista.methods.spotis.SPOTISAdapter.evaluate",
    "مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير": "mcda_vista.methods.vikor.VIKORAdapter",
    "مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_افتراضي_بارامس": "mcda_vista.methods.vikor.VIKORAdapter.default_params",
    "مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_بارام_سباك": "mcda_vista.methods.vikor.VIKORAdapter.param_space",
    "مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_يفالوات": "mcda_vista.methods.vikor.VIKORAdapter.evaluate",
    "مكدا_فيستا_ميثودس_قائمة_ميثودس": "mcda_vista.methods.list_methods",
    "مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير": "mcda_vista.methods.macbeth.MACBETHAdapter",
    "مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_افتراضي_بارامس": "mcda_vista.methods.macbeth.MACBETHAdapter.default_params",
    "مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_بارام_سباك": "mcda_vista.methods.macbeth.MACBETHAdapter.param_space",
    "مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_يفالوات": "mcda_vista.methods.macbeth.MACBETHAdapter.evaluate",
    "مكدا_فيستا_ميثودس_وتا_UTA_ادابتير": "mcda_vista.methods.uta.UTAAdapter",
    "مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_افتراضي_بارامس": "mcda_vista.methods.uta.UTAAdapter.default_params",
    "مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_بارام_سباك": "mcda_vista.methods.uta.UTAAdapter.param_space",
    "مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_يفالوات": "mcda_vista.methods.uta.UTAAdapter.evaluate",
    "مكدا_فيستا_ميثودس_وريست_وريست_ادابتير": "mcda_vista.methods.oreste.ORESTEAdapter",
    "مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_افتراضي_بارامس": "mcda_vista.methods.oreste.ORESTEAdapter.default_params",
    "مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_بارام_سباك": "mcda_vista.methods.oreste.ORESTEAdapter.param_space",
    "مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_يفالوات": "mcda_vista.methods.oreste.ORESTEAdapter.evaluate",
    "مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير": "mcda_vista.methods.etopsis.ETOPSISAdapter",
    "مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_افتراضي_بارامس": "mcda_vista.methods.etopsis.ETOPSISAdapter.default_params",
    "مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_بارام_سباك": "mcda_vista.methods.etopsis.ETOPSISAdapter.param_space",
    "مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_يفالوات": "mcda_vista.methods.etopsis.ETOPSISAdapter.evaluate",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير": "mcda_vista.methods.electre.ELECTREIIIAdapter",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_افتراضي_بارامس": "mcda_vista.methods.electre.ELECTREIIIAdapter.default_params",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_بارام_سباك": "mcda_vista.methods.electre.ELECTREIIIAdapter.param_space",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_يفالوات": "mcda_vista.methods.electre.ELECTREIIIAdapter.evaluate",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير": "mcda_vista.methods.electre.ELECTREIIIcAdapter",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_افتراضي_بارامس": "mcda_vista.methods.electre.ELECTREIIIcAdapter.default_params",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_بارام_سباك": "mcda_vista.methods.electre.ELECTREIIIcAdapter.param_space",
    "مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_يفالوات": "mcda_vista.methods.electre.ELECTREIIIcAdapter.evaluate",
    "مكدا_فيستا_يو_حمّل_فيستا": "mcda_vista.io.load_vista",
    "مكدا_فيستا_يو_حمّل_ليجاسي_ريلاتيونس": "mcda_vista.io.load_legacy_relations",
    "مكدا_فيستا_يو_ساف_فيستا": "mcda_vista.io.save_vista",
}

MCDA_VISTA_CONSTS = {
    "مكدا_فيستا_بلوتينج_GRID_فيجور_SCALE": "mcda_vista.plotting.GRID_FIGURE_SCALE",
    "مكدا_فيستا_بلوتينج_POINT_SIZE_BASE": "mcda_vista.plotting.POINT_SIZE_BASE",
    "مكدا_فيستا_بلوتينج_POINT_SIZE_MIN": "mcda_vista.plotting.POINT_SIZE_MIN",
    "مكدا_فيستا_بلوتينج_POINT_SIZE_ديفيسور": "mcda_vista.plotting.POINT_SIZE_DIVISOR",
    "مكدا_فيستا_بلوتينج_TYPE_تشيكينج": "mcda_vista.plotting.TYPE_CHECKING",
    "مكدا_فيستا_بلوتينج_كومباريسون_فيجور_SCALE": "mcda_vista.plotting.COMPARISON_FIGURE_SCALE",
    "مكدا_فيستا_بلوتينج_ليجيند_بوتوم_مارجين": "mcda_vista.plotting.LEGEND_BOTTOM_MARGIN",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_ERROR": "mcda_vista.relation.Relation.ERROR",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_WORSE": "mcda_vista.relation.Relation.WORSE",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_بيتير": "mcda_vista.relation.Relation.BETTER",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_ينديفيرينت": "mcda_vista.relation.Relation.INDIFFERENT",
    "مكدا_فيستا_ريلاتيون_ريلاتيون_ينكومبارابل": "mcda_vista.relation.Relation.INCOMPARABLE",
    "مكدا_فيستا_كونفيرتيرس_ROUND_ديجيتس": "mcda_vista.converters.ROUND_DIGITS",
    "مكدا_فيستا_ميثودس_TYPE_تشيكينج": "mcda_vista.methods.TYPE_CHECKING",
}

IMPORT_MODULES = ['mcda_vista', 'mcda_vista.app.dashboard', 'mcda_vista.converters', 'mcda_vista.core', 'mcda_vista.datasets', 'mcda_vista.fuzzy_utils', 'mcda_vista.io', 'mcda_vista.methods', 'mcda_vista.methods.assess', 'mcda_vista.methods.base', 'mcda_vista.methods.borda', 'mcda_vista.methods.electre', 'mcda_vista.methods.etopsis', 'mcda_vista.methods.macbeth', 'mcda_vista.methods.oreste', 'mcda_vista.methods.promethee', 'mcda_vista.methods.regime', 'mcda_vista.methods.saw', 'mcda_vista.methods.spotis', 'mcda_vista.methods.topsis', 'mcda_vista.methods.uta', 'mcda_vista.methods.vikor', 'mcda_vista.plotting', 'mcda_vista.protocol', 'mcda_vista.relation', 'mcda_vista.value_functions']
IMPORT_CHECK = r"(?<![\w.])(?:mcda_vista)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCDA_VISTA_HELP = [
    "# mcda_vista - مكتبة mcda_vista للغة APL",
]

_MCDA_VISTA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcda_vista_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCDA_VISTA_CONSTS:
        return MCDA_VISTA_CONSTS[word]
    if word in MCDA_VISTA_FUNCS:
        return MCDA_VISTA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCDA_VISTA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCDA_VISTA_TOKEN.sub(_mcda_vista_replace, text)
