# مكتبة mcda_vista للغة APL

مكتبة mcda_vista للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcda_vista`.

## التثبيت

```
عمار مكتبة تحميل mcda_vista
```

أو من داخل مشروعك:

```apl
استورد mcda_vista
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcda_vista`، فلازم تكون متسطبة:

```
pip install mcda-vista
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 121، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكدا_فيستا_اب_داشبورد_مين` | `mcda_vista.app.dashboard.main` | دالة |
| `مكدا_فيستا_بروتوكول_بروتوكول_ريبورت` | `mcda_vista.protocol.ProtocolReport` | دالة |
| `مكدا_فيستا_بروتوكول_بروتوكول_ريبورت_سوماري` | `mcda_vista.protocol.ProtocolReport.summary` | دالة |
| `مكدا_فيستا_بروتوكول_بلوت_بروتوكول_ريبورت` | `mcda_vista.protocol.plot_protocol_report` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_بريفيرينك_راتيو` | `mcda_vista.protocol.check_preference_ratio` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_ثيرد_التيرناتيف_ستابيليتي` | `mcda_vista.protocol.check_third_alternative_stability` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_دومينانك` | `mcda_vista.protocol.check_dominance` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_دياجونال_بريفيرينك` | `mcda_vista.protocol.check_diagonal_preference` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_راديال_بريفيرينك` | `mcda_vista.protocol.check_radial_preference` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_سيلف_ينديفيرينك` | `mcda_vista.protocol.check_self_indifference` | دالة |
| `مكدا_فيستا_بروتوكول_تشيك_نتيجة` | `mcda_vista.protocol.CheckResult` | دالة |
| `مكدا_فيستا_بروتوكول_سينسيتيفيتي_رو` | `mcda_vista.protocol.SensitivityRow` | دالة |
| `مكدا_فيستا_بروتوكول_شغّل_بروتوكول` | `mcda_vista.protocol.run_protocol` | دالة |
| `مكدا_فيستا_بلوتينج_بلوت_فيستا` | `mcda_vista.plotting.plot_vista` | دالة |
| `مكدا_فيستا_بلوتينج_بلوت_فيستا_جريد` | `mcda_vista.plotting.plot_vista_grid` | دالة |
| `مكدا_فيستا_بلوتينج_بلوت_فيستا_كومباريسون` | `mcda_vista.plotting.plot_vista_comparison` | دالة |
| `مكدا_فيستا_بلوتينج_فيستا_كولورماب` | `mcda_vista.plotting.vista_colormap` | دالة |
| `مكدا_فيستا_داتاسيتس_اوجمينت_ريجولار_جريد` | `mcda_vista.datasets.augment_regular_grid` | دالة |
| `مكدا_فيستا_داتاسيتس_اوجمينت_عشوائي` | `mcda_vista.datasets.augment_random` | دالة |
| `مكدا_فيستا_ريلاتيون_ريلاتيون` | `mcda_vista.relation.Relation` | دالة |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_فروم_اسم` | `mcda_vista.relation.Relation.from_name` | دالة |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_كولور_طبّق` | `mcda_vista.relation.Relation.color_map` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_توبسيس` | `mcda_vista.fuzzy_utils.fuzzy_topsis` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_فيكور` | `mcda_vista.fuzzy_utils.fuzzy_vikor` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_كوبراس` | `mcda_vista.fuzzy_utils.fuzzy_copras` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_مورا` | `mcda_vista.fuzzy_utils.fuzzy_moora` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_واسباس` | `mcda_vista.fuzzy_utils.fuzzy_waspas` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزي_يداس` | `mcda_vista.fuzzy_utils.fuzzy_edas` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزيفي_قيمة` | `mcda_vista.fuzzy_utils.fuzzify_value` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزيفي_ماتريكس` | `mcda_vista.fuzzy_utils.fuzzify_matrix` | دالة |
| `مكدا_فيستا_فوزي_وتيلس_فوزيفي_ويغتس` | `mcda_vista.fuzzy_utils.fuzzify_weights` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_جينيرات_بريكبوينتس` | `mcda_vista.value_functions.generate_breakpoints` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_جينيرات_بريكبوينتس_جين` | `mcda_vista.value_functions.generate_breakpoints_gain` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_جينيرات_قيم_فروم_01` | `mcda_vista.value_functions.generate_values_from_01` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_فيريفي_بريكبوينتس` | `mcda_vista.value_functions.verify_breakpoints` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_وتيليتي_من_قيمة` | `mcda_vista.value_functions.utility_of_value` | دالة |
| `مكدا_فيستا_قيمة_فونكتيونس_ويغتيد_وتيليتي_من_قيمة` | `mcda_vista.value_functions.weighted_utility_of_value` | دالة |
| `مكدا_فيستا_كور_جينيرات_فيستا` | `mcda_vista.core.generate_vista` | دالة |
| `مكدا_فيستا_كور_فيستا_جينيراتور` | `mcda_vista.core.VistaGenerator` | دالة |
| `مكدا_فيستا_كور_فيستا_جينيراتور_جينيرات` | `mcda_vista.core.VistaGenerator.generate` | دالة |
| `مكدا_فيستا_كور_فيستا_نتيجة` | `mcda_vista.core.VistaResult` | دالة |
| `مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_اجريجاتيس` | `mcda_vista.converters.relation_from_aggregates` | دالة |
| `مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_رانكس` | `mcda_vista.converters.relation_from_ranks` | دالة |
| `مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_كريديبيليتيس` | `mcda_vista.converters.relation_from_credibilities` | دالة |
| `مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_ناميد` | `mcda_vista.converters.relation_from_named` | دالة |
| `مكدا_فيستا_كونفيرتيرس_ريلاتيون_فروم_ناميد_نو_بمينوس` | `mcda_vista.converters.relation_from_named_no_pminus` | دالة |
| `مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير` | `mcda_vista.methods.base.MethodAdapter` | دالة |
| `مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.base.MethodAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_بارام_سباك` | `mcda_vista.methods.base.MethodAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_أساس_ميثود_ادابتير_يفالوات` | `mcda_vista.methods.base.MethodAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_أساس_هاندل_بيديسيسيون_وارنينجس` | `mcda_vista.methods.base.handle_pydecision_warnings` | دالة |
| `مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير` | `mcda_vista.methods.assess.ASSESSAdapter` | دالة |
| `مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.assess.ASSESSAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_بارام_سباك` | `mcda_vista.methods.assess.ASSESSAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_اسيس_اسيس_ادابتير_يفالوات` | `mcda_vista.methods.assess.ASSESSAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير` | `mcda_vista.methods.promethee.PROMETHEEIAdapter` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_2` | `mcda_vista.methods.promethee.PROMETHEEIIAdapter` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_3` | `mcda_vista.methods.promethee.PROMETHEEIIIAdapter` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.promethee.PROMETHEEIAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس_2` | `mcda_vista.methods.promethee.PROMETHEEIIAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_افتراضي_بارامس_3` | `mcda_vista.methods.promethee.PROMETHEEIIIAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك` | `mcda_vista.methods.promethee.PROMETHEEIAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك_2` | `mcda_vista.methods.promethee.PROMETHEEIIAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_بارام_سباك_3` | `mcda_vista.methods.promethee.PROMETHEEIIIAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات` | `mcda_vista.methods.promethee.PROMETHEEIAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات_2` | `mcda_vista.methods.promethee.PROMETHEEIIAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_بروميثي_بروميثي_ادابتير_يفالوات_3` | `mcda_vista.methods.promethee.PROMETHEEIIIAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير` | `mcda_vista.methods.borda.BordaAdapter` | دالة |
| `مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.borda.BordaAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_بارام_سباك` | `mcda_vista.methods.borda.BordaAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_بوردا_بوردا_ادابتير_يفالوات` | `mcda_vista.methods.borda.BordaAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير` | `mcda_vista.methods.topsis.TOPSISAdapter` | دالة |
| `مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.topsis.TOPSISAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_بارام_سباك` | `mcda_vista.methods.topsis.TOPSISAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_توبسيس_توبسيس_ادابتير_يفالوات` | `mcda_vista.methods.topsis.TOPSISAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_جلب_ميثود` | `mcda_vista.methods.get_method` | دالة |
| `مكدا_فيستا_ميثودس_ريجيستير_ميثود` | `mcda_vista.methods.register_method` | دالة |
| `مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير` | `mcda_vista.methods.regime.REGIMEAdapter` | دالة |
| `مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.regime.REGIMEAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_بارام_سباك` | `mcda_vista.methods.regime.REGIMEAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_ريجيم_ريجيم_ادابتير_يفالوات` | `mcda_vista.methods.regime.REGIMEAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_ساو_SAW_ادابتير` | `mcda_vista.methods.saw.SAWAdapter` | دالة |
| `مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.saw.SAWAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_بارام_سباك` | `mcda_vista.methods.saw.SAWAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_ساو_SAW_ادابتير_يفالوات` | `mcda_vista.methods.saw.SAWAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير` | `mcda_vista.methods.spotis.SPOTISAdapter` | دالة |
| `مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.spotis.SPOTISAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_بارام_سباك` | `mcda_vista.methods.spotis.SPOTISAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_سبوتيس_سبوتيس_ادابتير_يفالوات` | `mcda_vista.methods.spotis.SPOTISAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير` | `mcda_vista.methods.vikor.VIKORAdapter` | دالة |
| `مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.vikor.VIKORAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_بارام_سباك` | `mcda_vista.methods.vikor.VIKORAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_فيكور_VIKOR_ادابتير_يفالوات` | `mcda_vista.methods.vikor.VIKORAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_قائمة_ميثودس` | `mcda_vista.methods.list_methods` | دالة |
| `مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير` | `mcda_vista.methods.macbeth.MACBETHAdapter` | دالة |
| `مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.macbeth.MACBETHAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_بارام_سباك` | `mcda_vista.methods.macbeth.MACBETHAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_ماكبيث_ماكبيث_ادابتير_يفالوات` | `mcda_vista.methods.macbeth.MACBETHAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_وتا_UTA_ادابتير` | `mcda_vista.methods.uta.UTAAdapter` | دالة |
| `مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.uta.UTAAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_بارام_سباك` | `mcda_vista.methods.uta.UTAAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_وتا_UTA_ادابتير_يفالوات` | `mcda_vista.methods.uta.UTAAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_وريست_وريست_ادابتير` | `mcda_vista.methods.oreste.ORESTEAdapter` | دالة |
| `مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.oreste.ORESTEAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_بارام_سباك` | `mcda_vista.methods.oreste.ORESTEAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_وريست_وريست_ادابتير_يفالوات` | `mcda_vista.methods.oreste.ORESTEAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير` | `mcda_vista.methods.etopsis.ETOPSISAdapter` | دالة |
| `مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.etopsis.ETOPSISAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_بارام_سباك` | `mcda_vista.methods.etopsis.ETOPSISAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_يتوبسيس_يتوبسيس_ادابتير_يفالوات` | `mcda_vista.methods.etopsis.ETOPSISAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير` | `mcda_vista.methods.electre.ELECTREIIIAdapter` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.electre.ELECTREIIIAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_بارام_سباك` | `mcda_vista.methods.electre.ELECTREIIIAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_ادابتير_يفالوات` | `mcda_vista.methods.electre.ELECTREIIIAdapter.evaluate` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير` | `mcda_vista.methods.electre.ELECTREIIIcAdapter` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_افتراضي_بارامس` | `mcda_vista.methods.electre.ELECTREIIIcAdapter.default_params` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_بارام_سباك` | `mcda_vista.methods.electre.ELECTREIIIcAdapter.param_space` | دالة |
| `مكدا_فيستا_ميثودس_يليكتر_يليكتري_يك_ادابتير_يفالوات` | `mcda_vista.methods.electre.ELECTREIIIcAdapter.evaluate` | دالة |
| `مكدا_فيستا_يو_حمّل_فيستا` | `mcda_vista.io.load_vista` | دالة |
| `مكدا_فيستا_يو_حمّل_ليجاسي_ريلاتيونس` | `mcda_vista.io.load_legacy_relations` | دالة |
| `مكدا_فيستا_يو_ساف_فيستا` | `mcda_vista.io.save_vista` | دالة |
| `مكدا_فيستا_بلوتينج_GRID_فيجور_SCALE` | `mcda_vista.plotting.GRID_FIGURE_SCALE` | ثابت |
| `مكدا_فيستا_بلوتينج_POINT_SIZE_BASE` | `mcda_vista.plotting.POINT_SIZE_BASE` | ثابت |
| `مكدا_فيستا_بلوتينج_POINT_SIZE_MIN` | `mcda_vista.plotting.POINT_SIZE_MIN` | ثابت |
| `مكدا_فيستا_بلوتينج_POINT_SIZE_ديفيسور` | `mcda_vista.plotting.POINT_SIZE_DIVISOR` | ثابت |
| `مكدا_فيستا_بلوتينج_TYPE_تشيكينج` | `mcda_vista.plotting.TYPE_CHECKING` | ثابت |
| `مكدا_فيستا_بلوتينج_كومباريسون_فيجور_SCALE` | `mcda_vista.plotting.COMPARISON_FIGURE_SCALE` | ثابت |
| `مكدا_فيستا_بلوتينج_ليجيند_بوتوم_مارجين` | `mcda_vista.plotting.LEGEND_BOTTOM_MARGIN` | ثابت |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_ERROR` | `mcda_vista.relation.Relation.ERROR` | ثابت |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_WORSE` | `mcda_vista.relation.Relation.WORSE` | ثابت |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_بيتير` | `mcda_vista.relation.Relation.BETTER` | ثابت |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_ينديفيرينت` | `mcda_vista.relation.Relation.INDIFFERENT` | ثابت |
| `مكدا_فيستا_ريلاتيون_ريلاتيون_ينكومبارابل` | `mcda_vista.relation.Relation.INCOMPARABLE` | ثابت |
| `مكدا_فيستا_كونفيرتيرس_ROUND_ديجيتس` | `mcda_vista.converters.ROUND_DIGITS` | ثابت |
| `مكدا_فيستا_ميثودس_TYPE_تشيكينج` | `mcda_vista.methods.TYPE_CHECKING` | ثابت |
