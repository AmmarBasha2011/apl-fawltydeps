# مكتبة fawltydeps للغة APL

مكتبة fawltydeps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fawltydeps`.

## التثبيت

```
عمار مكتبة تحميل fawltydeps
```

أو من داخل مشروعك:

```apl
استورد fawltydeps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fawltydeps`، فلازم تكون متسطبة:

```
pip install fawltydeps
```

## الكلمات اللي بتضيفها

**154 عنصراً عربياً** (الدوال: 148، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاولتيديبس_أنواع_بارسيد_يمبورت` | `fawltydeps.types.ParsedImport` | دالة |
| `فاولتيديبس_أنواع_بارسير_تشويك` | `fawltydeps.types.ParserChoice` | دالة |
| `فاولتيديبس_أنواع_بي_ينف_ساورك` | `fawltydeps.types.PyEnvSource` | دالة |
| `فاولتيديبس_أنواع_بي_ينف_ساورك_ريندير` | `fawltydeps.types.PyEnvSource.render` | دالة |
| `فاولتيديبس_أنواع_ديبس_ساورك` | `fawltydeps.types.DepsSource` | دالة |
| `فاولتيديبس_أنواع_ديبس_ساورك_ريندير` | `fawltydeps.types.DepsSource.render` | دالة |
| `فاولتيديبس_أنواع_ديكلاريد_ديبيندينسي` | `fawltydeps.types.DeclaredDependency` | دالة |
| `فاولتيديبس_أنواع_ساورك` | `fawltydeps.types.Source` | دالة |
| `فاولتيديبس_أنواع_ساورك_ريندير` | `fawltydeps.types.Source.render` | دالة |
| `فاولتيديبس_أنواع_كود_ساورك` | `fawltydeps.types.CodeSource` | دالة |
| `فاولتيديبس_أنواع_كود_ساورك_ريندير` | `fawltydeps.types.CodeSource.render` | دالة |
| `فاولتيديبس_أنواع_لوكاتيون` | `fawltydeps.types.Location` | دالة |
| `فاولتيديبس_أنواع_لوكاتيون_سوبلي` | `fawltydeps.types.Location.supply` | دالة |
| `فاولتيديبس_أنواع_ونبارسيبل_مسار_خطأ` | `fawltydeps.types.UnparseablePathError` | دالة |
| `فاولتيديبس_أنواع_ونديكلاريد_ديبيندينسي` | `fawltydeps.types.UndeclaredDependency` | دالة |
| `فاولتيديبس_أنواع_ونديكلاريد_ديبيندينسي_ريندير` | `fawltydeps.types.UndeclaredDependency.render` | دالة |
| `فاولتيديبس_أنواع_ونريسولفيد_ديبيندينسيس_خطأ` | `fawltydeps.types.UnresolvedDependenciesError` | دالة |
| `فاولتيديبس_أنواع_ونوسيد_ديبيندينسي` | `fawltydeps.types.UnusedDependency` | دالة |
| `فاولتيديبس_أنواع_ونوسيد_ديبيندينسي_ريندير` | `fawltydeps.types.UnusedDependency.render` | دالة |
| `فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير` | `fawltydeps.packages.BasePackageResolver` | دالة |
| `فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير_لوكوب_باكاجيس` | `fawltydeps.packages.BasePackageResolver.lookup_packages` | دالة |
| `فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير_لوكوب_يمبورت` | `fawltydeps.packages.BasePackageResolver.lookup_import` | دالة |
| `فاولتيديبس_باكاجيس_باكاج` | `fawltydeps.packages.Package` | دالة |
| `فاولتيديبس_باكاجيس_باكاج_ستوبيد_يمبورتس` | `fawltydeps.packages.Package.stubbed_imports` | دالة |
| `فاولتيديبس_باكاجيس_باكاج_نورماليز_اسم` | `fawltydeps.packages.Package.normalize_name` | دالة |
| `فاولتيديبس_باكاجيس_باكاج_نورماليزيد_اسم` | `fawltydeps.packages.Package.normalized_name` | دالة |
| `فاولتيديبس_باكاجيس_باكاج_هل_وسيد` | `fawltydeps.packages.Package.is_used` | دالة |
| `فاولتيديبس_باكاجيس_بينف_ساورسيس` | `fawltydeps.packages.pyenv_sources` | دالة |
| `فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير` | `fawltydeps.packages.TemporaryAutoInstallResolver` | دالة |
| `فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_تيمب_ينستاليد_ريكويريمينتس` | `fawltydeps.packages.TemporaryAutoInstallResolver.temp_installed_requirements` | دالة |
| `فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_لوكوب_باكاجيس` | `fawltydeps.packages.TemporaryAutoInstallResolver.lookup_packages` | دالة |
| `فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_ينستاليد_ريكويريمينتس` | `fawltydeps.packages.TemporaryAutoInstallResolver.installed_requirements` | دالة |
| `فاولتيديبس_باكاجيس_راكم_مابينجس` | `fawltydeps.packages.accumulate_mappings` | دالة |
| `فاولتيديبس_باكاجيس_ريسولف_ديبيندينسيس` | `fawltydeps.packages.resolve_dependencies` | دالة |
| `فاولتيديبس_باكاجيس_سوجيست_باكاجيس` | `fawltydeps.packages.suggest_packages` | دالة |
| `فاولتيديبس_باكاجيس_سيتوب_ريسولفيرس` | `fawltydeps.packages.setup_resolvers` | دالة |
| `فاولتيديبس_باكاجيس_سيس_مسار_باكاج_ريسولفير` | `fawltydeps.packages.SysPathPackageResolver` | دالة |
| `فاولتيديبس_باكاجيس_سيس_مسار_باكاج_ريسولفير_باكاجيس` | `fawltydeps.packages.SysPathPackageResolver.packages` | دالة |
| `فاولتيديبس_باكاجيس_فاليدات_بينف_ساورك` | `fawltydeps.packages.validate_pyenv_source` | دالة |
| `فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير` | `fawltydeps.packages.LocalPackageResolver` | دالة |
| `فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير_باكاجيس` | `fawltydeps.packages.LocalPackageResolver.packages` | دالة |
| `فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير_جد_باكاج_ديرس` | `fawltydeps.packages.LocalPackageResolver.find_package_dirs` | دالة |
| `فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج` | `fawltydeps.packages.UserDefinedMapping` | دالة |
| `فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_باكاجيس` | `fawltydeps.packages.UserDefinedMapping.packages` | دالة |
| `فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_لوكوب_باكاجيس` | `fawltydeps.packages.UserDefinedMapping.lookup_packages` | دالة |
| `فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_لوكوب_يمبورت` | `fawltydeps.packages.UserDefinedMapping.lookup_import` | دالة |
| `فاولتيديبس_باكاجيس_يدينتيتي_مابينج` | `fawltydeps.packages.IdentityMapping` | دالة |
| `فاولتيديبس_باكاجيس_يدينتيتي_مابينج_لوكوب_باكاج` | `fawltydeps.packages.IdentityMapping.lookup_package` | دالة |
| `فاولتيديبس_باكاجيس_يدينتيتي_مابينج_لوكوب_باكاجيس` | `fawltydeps.packages.IdentityMapping.lookup_packages` | دالة |
| `فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير` | `fawltydeps.packages.InstalledPackageResolver` | دالة |
| `فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_باكاجيس` | `fawltydeps.packages.InstalledPackageResolver.packages` | دالة |
| `فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_لوكوب_باكاجيس` | `fawltydeps.packages.InstalledPackageResolver.lookup_packages` | دالة |
| `فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_لوكوب_يمبورت` | `fawltydeps.packages.InstalledPackageResolver.lookup_import` | دالة |
| `فاولتيديبس_ترافيرس_بروجيكت_جد_ساورسيس` | `fawltydeps.traverse_project.find_sources` | دالة |
| `فاولتيديبس_تشيك_كالكولات_ونديكلاريد` | `fawltydeps.check.calculate_undeclared` | دالة |
| `فاولتيديبس_تشيك_كالكولات_ونوسيد` | `fawltydeps.check.calculate_unused` | دالة |
| `فاولتيديبس_تشيك_هل_يجنوريد` | `fawltydeps.check.is_ignored` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_بارس_جيتيجنور` | `fawltydeps.gitignore_parser.parse_gitignore` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_بارس_جيتيجنور_أسطر` | `fawltydeps.gitignore_parser.parse_gitignore_lines` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_رول` | `fawltydeps.gitignore_parser.Rule` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_رول_خطأ` | `fawltydeps.gitignore_parser.RuleError` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_رول_طابق` | `fawltydeps.gitignore_parser.Rule.match` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_رول_فروم_باتيرن` | `fawltydeps.gitignore_parser.Rule.from_pattern` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_رول_ميسينج` | `fawltydeps.gitignore_parser.RuleMissing` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_طابق_روليس` | `fawltydeps.gitignore_parser.match_rules` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_فنماتش_باثنام_إلى_ريجيكس` | `fawltydeps.gitignore_parser.fnmatch_pathname_to_regex` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ترافيرسال_ستيب` | `fawltydeps.dir_traversal.TraversalStep` | دالة |
| `فاولتيديبس_دير_ترافيرسال_دير_يد` | `fawltydeps.dir_traversal.DirId` | دالة |
| `فاولتيديبس_دير_ترافيرسال_دير_يد_فروم_ابس_مسار` | `fawltydeps.dir_traversal.DirId.from_abs_path` | دالة |
| `فاولتيديبس_دير_ترافيرسال_دير_يد_فروم_مسار` | `fawltydeps.dir_traversal.DirId.from_path` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال` | `fawltydeps.dir_traversal.DirectoryTraversal` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_أضف` | `fawltydeps.dir_traversal.DirectoryTraversal.add` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_استثناء` | `fawltydeps.dir_traversal.DirectoryTraversal.exclude` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_استثناء_فروم` | `fawltydeps.dir_traversal.DirectoryTraversal.exclude_from` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_ترافيرس` | `fawltydeps.dir_traversal.DirectoryTraversal.traverse` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_سكيب_دير` | `fawltydeps.dir_traversal.DirectoryTraversal.skip_dir` | دالة |
| `فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_هل_يكسكلوديد` | `fawltydeps.dir_traversal.DirectoryTraversal.is_excluded` | دالة |
| `فاولتيديبس_سيتينجس_اقرأ_بارسير_تشويك` | `fawltydeps.settings.read_parser_choice` | دالة |
| `فاولتيديبس_سيتينجس_اكتيون` | `fawltydeps.settings.Action` | دالة |
| `فاولتيديبس_سيتينجس_اوتبوت_فورمات` | `fawltydeps.settings.OutputFormat` | دالة |
| `فاولتيديبس_سيتينجس_بارس_مسار_ور_ستدين` | `fawltydeps.settings.parse_path_or_stdin` | دالة |
| `فاولتيديبس_سيتينجس_برينت_تومل_إعداد` | `fawltydeps.settings.print_toml_config` | دالة |
| `فاولتيديبس_سيتينجس_بيبروجيكت_تومل_سيتينجس_ساورك` | `fawltydeps.settings.PyprojectTomlSettingsSource` | دالة |
| `فاولتيديبس_سيتينجس_بيبروجيكت_تومل_سيتينجس_ساورك_جلب_سيكتيون` | `fawltydeps.settings.PyprojectTomlSettingsSource.get_section` | دالة |
| `فاولتيديبس_سيتينجس_سيتينجس` | `fawltydeps.settings.Settings` | دالة |
| `فاولتيديبس_سيتينجس_سيتينجس_إعداد` | `fawltydeps.settings.Settings.config` | دالة |
| `فاولتيديبس_سيتينجس_سيتينجس_إنشاء` | `fawltydeps.settings.Settings.create` | دالة |
| `فاولتيديبس_سيتينجس_ورديريد_ينوم` | `fawltydeps.settings.OrderedEnum` | دالة |
| `فاولتيديبس_كلي_بارسير_ارجبارس_اتحاد_اكتيون` | `fawltydeps.cli_parser.ArgparseUnionAction` | دالة |
| `فاولتيديبس_كلي_بارسير_بوبولات_اوتبوت_فورماتس` | `fawltydeps.cli_parser.populate_output_formats` | دالة |
| `فاولتيديبس_كلي_بارسير_بوبولات_بارسير_اكتيونس` | `fawltydeps.cli_parser.populate_parser_actions` | دالة |
| `فاولتيديبس_كلي_بارسير_بوبولات_بارسير_باثس_خيارات` | `fawltydeps.cli_parser.populate_parser_paths_options` | دالة |
| `فاولتيديبس_كلي_بارسير_بوبولات_بارسير_كونفيجوراتيون` | `fawltydeps.cli_parser.populate_parser_configuration` | دالة |
| `فاولتيديبس_كلي_بارسير_بوبولات_بارسير_وثير_خيارات` | `fawltydeps.cli_parser.populate_parser_other_options` | دالة |
| `فاولتيديبس_كلي_بارسير_بويلد_بارسير` | `fawltydeps.cli_parser.build_parser` | دالة |
| `فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير` | `fawltydeps.limited_eval.VariableTracker` | دالة |
| `فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير_ريسولف` | `fawltydeps.limited_eval.VariableTracker.resolve` | دالة |
| `فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير_يفالوات` | `fawltydeps.limited_eval.VariableTracker.evaluate` | دالة |
| `فاولتيديبس_ليميتيد_يفال_كانوت_ريسولف` | `fawltydeps.limited_eval.CannotResolve` | دالة |
| `فاولتيديبس_مين_اسيجن_يكسيت_كود` | `fawltydeps.main.assign_exit_code` | دالة |
| `فاولتيديبس_مين_اناليسيس` | `fawltydeps.main.Analysis` | دالة |
| `فاولتيديبس_مين_اناليسيس_إنشاء` | `fawltydeps.main.Analysis.create` | دالة |
| `فاولتيديبس_مين_اناليسيس_برينت_جسون` | `fawltydeps.main.Analysis.print_json` | دالة |
| `فاولتيديبس_مين_اناليسيس_برينت_هومان_ريدابل` | `fawltydeps.main.Analysis.print_human_readable` | دالة |
| `فاولتيديبس_مين_اناليسيس_ديكلاريد_ديبس` | `fawltydeps.main.Analysis.declared_deps` | دالة |
| `فاولتيديبس_مين_اناليسيس_ريسولفيد_ديبس` | `fawltydeps.main.Analysis.resolved_deps` | دالة |
| `فاولتيديبس_مين_اناليسيس_ريسولفيرس` | `fawltydeps.main.Analysis.resolvers` | دالة |
| `فاولتيديبس_مين_اناليسيس_ساورسيس` | `fawltydeps.main.Analysis.sources` | دالة |
| `فاولتيديبس_مين_اناليسيس_سوكسيس_ميساج` | `fawltydeps.main.Analysis.success_message` | دالة |
| `فاولتيديبس_مين_اناليسيس_هل_ينابليد` | `fawltydeps.main.Analysis.is_enabled` | دالة |
| `فاولتيديبس_مين_اناليسيس_ونديكلاريد_ديبس` | `fawltydeps.main.Analysis.undeclared_deps` | دالة |
| `فاولتيديبس_مين_اناليسيس_ونوسيد_ديبس` | `fawltydeps.main.Analysis.unused_deps` | دالة |
| `فاولتيديبس_مين_اناليسيس_يمبورتس` | `fawltydeps.main.Analysis.imports` | دالة |
| `فاولتيديبس_مين_برينت_اوتبوت` | `fawltydeps.main.print_output` | دالة |
| `فاولتيديبس_مين_مين` | `fawltydeps.main.main` | دالة |
| `فاولتيديبس_وتيلس_ديرس_بيتوين` | `fawltydeps.utils.dirs_between` | دالة |
| `فاولتيديبس_وتيلس_سيت_باكاجيس` | `fawltydeps.utils.site_packages` | دالة |
| `فاولتيديبس_وتيلس_فيرسيون` | `fawltydeps.utils.version` | دالة |
| `فاولتيديبس_وتيلس_هيد_داتاكلاس_فيلدس` | `fawltydeps.utils.hide_dataclass_fields` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_أول_ابليكابل_بارسير` | `fawltydeps.extract_deps.first_applicable_parser` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بارس_ساورسيس` | `fawltydeps.extract_deps.parse_sources` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بارس_ساورك` | `fawltydeps.extract_deps.parse_source` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بارسينج_ستراتيجي` | `fawltydeps.extract_deps.ParsingStrategy` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بويتري_بيبروجيكت_ديبيندينسيس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_poetry_pyproject_dependencies` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيب_621_بيبروجيكت_كونتينتس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_pep621_pyproject_contents` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيب_735_بيبروجيكت_كونتينتس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_pep735_pyproject_contents` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيبروجيكت_تومل` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_pyproject_toml` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيبروجيكت_يليمينتس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_pyproject_elements` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيكسي_بيبروجيكت_ديبيندينسيس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_pixi_pyproject_dependencies` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_ديناميك_بيبروجيكت_كونتينتس` | `fawltydeps.extract_deps.pyproject_toml_parser.parse_dynamic_pyproject_contents` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_بيكسي_تومل_بارسير_بارس_بيكسي_تومل` | `fawltydeps.extract_deps.pixi_toml_parser.parse_pixi_toml` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ريكويريمينتس_بارسير_بارس_ريكويريمينتس_تكست` | `fawltydeps.extract_deps.requirements_parser.parse_requirements_txt` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ريكويريمينتس_بارسير_بارس_واحد_ريق` | `fawltydeps.extract_deps.requirements_parser.parse_one_req` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_سيتوب_بي_بارسير_بارس_سيتوب_بي` | `fawltydeps.extract_deps.setup_py_parser.parse_setup_py` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_سيتوب_بي_بارسير_ديبيندينسي_بارسينج_خطأ` | `fawltydeps.extract_deps.setup_py_parser.DependencyParsingError` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_سيتوب_كفج_بارسير_بارس_سيتوب_كفج` | `fawltydeps.extract_deps.setup_cfg_parser.parse_setup_cfg` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_فاليدات_ديبس_ساورك` | `fawltydeps.extract_deps.validate_deps_source` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_واحد_كوندا_ديب` | `fawltydeps.extract_deps.environment_yml_parser.parse_one_conda_dep` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_ينفيرونمينت_يمل` | `fawltydeps.extract_deps.environment_yml_parser.parse_environment_yml` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_ينفيرونمينت_يمل_ديبس` | `fawltydeps.extract_deps.environment_yml_parser.parse_environment_yml_deps` | دالة |
| `فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_ينفاليد_كوندا_ريكويريمينت` | `fawltydeps.extract_deps.environment_yml_parser.InvalidCondaRequirement` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_بارس_بيثون_ملف` | `fawltydeps.extract_imports.parse_python_file` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_بارس_ساورسيس` | `fawltydeps.extract_imports.parse_sources` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_بارس_ساورك` | `fawltydeps.extract_imports.parse_source` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_بارس_كود` | `fawltydeps.extract_imports.parse_code` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_بارس_نوتيبوك_ملف` | `fawltydeps.extract_imports.parse_notebook_file` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_فاليدات_كود_ساورك` | `fawltydeps.extract_imports.validate_code_source` | دالة |
| `فاولتيديبس_يكستراكت_يمبورتس_ماك_يسورت_إعداد` | `fawltydeps.extract_imports.make_isort_config` | دالة |
| `فاولتيديبس_جيتيجنور_بارسير_SEPS_GROUP` | `fawltydeps.gitignore_parser.SEPS_GROUP` | ثابت |
| `فاولتيديبس_جيتيجنور_بارسير_نونسيب` | `fawltydeps.gitignore_parser.NONSEP` | ثابت |
| `فاولتيديبس_مين_فيربوس_برومبت` | `fawltydeps.main.VERBOSE_PROMPT` | ثابت |
| `فاولتيديبس_مين_ونديكلاريد_DEPS_اوتبوت_بريفيكس` | `fawltydeps.main.UNDECLARED_DEPS_OUTPUT_PREFIX` | ثابت |
| `فاولتيديبس_مين_ونوسيد_DEPS_اوتبوت_بريفيكس` | `fawltydeps.main.UNUSED_DEPS_OUTPUT_PREFIX` | ثابت |
| `فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_ERROR_ميساج_تيمبلات` | `fawltydeps.extract_deps.pyproject_toml_parser.ERROR_MESSAGE_TEMPLATE` | ثابت |
