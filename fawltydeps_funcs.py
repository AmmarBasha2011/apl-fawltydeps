"""مولّد تلقائياً — مكتبة fawltydeps لـ APL.

مكتبة fawltydeps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fawltydeps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAWLTYDEPS_FUNCS = {
    "فاولتيديبس_أنواع_بارسيد_يمبورت": "fawltydeps.types.ParsedImport",
    "فاولتيديبس_أنواع_بارسير_تشويك": "fawltydeps.types.ParserChoice",
    "فاولتيديبس_أنواع_بي_ينف_ساورك": "fawltydeps.types.PyEnvSource",
    "فاولتيديبس_أنواع_بي_ينف_ساورك_ريندير": "fawltydeps.types.PyEnvSource.render",
    "فاولتيديبس_أنواع_ديبس_ساورك": "fawltydeps.types.DepsSource",
    "فاولتيديبس_أنواع_ديبس_ساورك_ريندير": "fawltydeps.types.DepsSource.render",
    "فاولتيديبس_أنواع_ديكلاريد_ديبيندينسي": "fawltydeps.types.DeclaredDependency",
    "فاولتيديبس_أنواع_ساورك": "fawltydeps.types.Source",
    "فاولتيديبس_أنواع_ساورك_ريندير": "fawltydeps.types.Source.render",
    "فاولتيديبس_أنواع_كود_ساورك": "fawltydeps.types.CodeSource",
    "فاولتيديبس_أنواع_كود_ساورك_ريندير": "fawltydeps.types.CodeSource.render",
    "فاولتيديبس_أنواع_لوكاتيون": "fawltydeps.types.Location",
    "فاولتيديبس_أنواع_لوكاتيون_سوبلي": "fawltydeps.types.Location.supply",
    "فاولتيديبس_أنواع_ونبارسيبل_مسار_خطأ": "fawltydeps.types.UnparseablePathError",
    "فاولتيديبس_أنواع_ونديكلاريد_ديبيندينسي": "fawltydeps.types.UndeclaredDependency",
    "فاولتيديبس_أنواع_ونديكلاريد_ديبيندينسي_ريندير": "fawltydeps.types.UndeclaredDependency.render",
    "فاولتيديبس_أنواع_ونريسولفيد_ديبيندينسيس_خطأ": "fawltydeps.types.UnresolvedDependenciesError",
    "فاولتيديبس_أنواع_ونوسيد_ديبيندينسي": "fawltydeps.types.UnusedDependency",
    "فاولتيديبس_أنواع_ونوسيد_ديبيندينسي_ريندير": "fawltydeps.types.UnusedDependency.render",
    "فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير": "fawltydeps.packages.BasePackageResolver",
    "فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير_لوكوب_باكاجيس": "fawltydeps.packages.BasePackageResolver.lookup_packages",
    "فاولتيديبس_باكاجيس_أساس_باكاج_ريسولفير_لوكوب_يمبورت": "fawltydeps.packages.BasePackageResolver.lookup_import",
    "فاولتيديبس_باكاجيس_باكاج": "fawltydeps.packages.Package",
    "فاولتيديبس_باكاجيس_باكاج_ستوبيد_يمبورتس": "fawltydeps.packages.Package.stubbed_imports",
    "فاولتيديبس_باكاجيس_باكاج_نورماليز_اسم": "fawltydeps.packages.Package.normalize_name",
    "فاولتيديبس_باكاجيس_باكاج_نورماليزيد_اسم": "fawltydeps.packages.Package.normalized_name",
    "فاولتيديبس_باكاجيس_باكاج_هل_وسيد": "fawltydeps.packages.Package.is_used",
    "فاولتيديبس_باكاجيس_بينف_ساورسيس": "fawltydeps.packages.pyenv_sources",
    "فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير": "fawltydeps.packages.TemporaryAutoInstallResolver",
    "فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_تيمب_ينستاليد_ريكويريمينتس": "fawltydeps.packages.TemporaryAutoInstallResolver.temp_installed_requirements",
    "فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_لوكوب_باكاجيس": "fawltydeps.packages.TemporaryAutoInstallResolver.lookup_packages",
    "فاولتيديبس_باكاجيس_تيمبوراري_اوتو_ينستال_ريسولفير_ينستاليد_ريكويريمينتس": "fawltydeps.packages.TemporaryAutoInstallResolver.installed_requirements",
    "فاولتيديبس_باكاجيس_راكم_مابينجس": "fawltydeps.packages.accumulate_mappings",
    "فاولتيديبس_باكاجيس_ريسولف_ديبيندينسيس": "fawltydeps.packages.resolve_dependencies",
    "فاولتيديبس_باكاجيس_سوجيست_باكاجيس": "fawltydeps.packages.suggest_packages",
    "فاولتيديبس_باكاجيس_سيتوب_ريسولفيرس": "fawltydeps.packages.setup_resolvers",
    "فاولتيديبس_باكاجيس_سيس_مسار_باكاج_ريسولفير": "fawltydeps.packages.SysPathPackageResolver",
    "فاولتيديبس_باكاجيس_سيس_مسار_باكاج_ريسولفير_باكاجيس": "fawltydeps.packages.SysPathPackageResolver.packages",
    "فاولتيديبس_باكاجيس_فاليدات_بينف_ساورك": "fawltydeps.packages.validate_pyenv_source",
    "فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير": "fawltydeps.packages.LocalPackageResolver",
    "فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير_باكاجيس": "fawltydeps.packages.LocalPackageResolver.packages",
    "فاولتيديبس_باكاجيس_لوكال_باكاج_ريسولفير_جد_باكاج_ديرس": "fawltydeps.packages.LocalPackageResolver.find_package_dirs",
    "فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج": "fawltydeps.packages.UserDefinedMapping",
    "فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_باكاجيس": "fawltydeps.packages.UserDefinedMapping.packages",
    "فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_لوكوب_باكاجيس": "fawltydeps.packages.UserDefinedMapping.lookup_packages",
    "فاولتيديبس_باكاجيس_وسير_ديفينيد_مابينج_لوكوب_يمبورت": "fawltydeps.packages.UserDefinedMapping.lookup_import",
    "فاولتيديبس_باكاجيس_يدينتيتي_مابينج": "fawltydeps.packages.IdentityMapping",
    "فاولتيديبس_باكاجيس_يدينتيتي_مابينج_لوكوب_باكاج": "fawltydeps.packages.IdentityMapping.lookup_package",
    "فاولتيديبس_باكاجيس_يدينتيتي_مابينج_لوكوب_باكاجيس": "fawltydeps.packages.IdentityMapping.lookup_packages",
    "فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير": "fawltydeps.packages.InstalledPackageResolver",
    "فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_باكاجيس": "fawltydeps.packages.InstalledPackageResolver.packages",
    "فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_لوكوب_باكاجيس": "fawltydeps.packages.InstalledPackageResolver.lookup_packages",
    "فاولتيديبس_باكاجيس_ينستاليد_باكاج_ريسولفير_لوكوب_يمبورت": "fawltydeps.packages.InstalledPackageResolver.lookup_import",
    "فاولتيديبس_ترافيرس_بروجيكت_جد_ساورسيس": "fawltydeps.traverse_project.find_sources",
    "فاولتيديبس_تشيك_كالكولات_ونديكلاريد": "fawltydeps.check.calculate_undeclared",
    "فاولتيديبس_تشيك_كالكولات_ونوسيد": "fawltydeps.check.calculate_unused",
    "فاولتيديبس_تشيك_هل_يجنوريد": "fawltydeps.check.is_ignored",
    "فاولتيديبس_جيتيجنور_بارسير_بارس_جيتيجنور": "fawltydeps.gitignore_parser.parse_gitignore",
    "فاولتيديبس_جيتيجنور_بارسير_بارس_جيتيجنور_أسطر": "fawltydeps.gitignore_parser.parse_gitignore_lines",
    "فاولتيديبس_جيتيجنور_بارسير_رول": "fawltydeps.gitignore_parser.Rule",
    "فاولتيديبس_جيتيجنور_بارسير_رول_خطأ": "fawltydeps.gitignore_parser.RuleError",
    "فاولتيديبس_جيتيجنور_بارسير_رول_طابق": "fawltydeps.gitignore_parser.Rule.match",
    "فاولتيديبس_جيتيجنور_بارسير_رول_فروم_باتيرن": "fawltydeps.gitignore_parser.Rule.from_pattern",
    "فاولتيديبس_جيتيجنور_بارسير_رول_ميسينج": "fawltydeps.gitignore_parser.RuleMissing",
    "فاولتيديبس_جيتيجنور_بارسير_طابق_روليس": "fawltydeps.gitignore_parser.match_rules",
    "فاولتيديبس_جيتيجنور_بارسير_فنماتش_باثنام_إلى_ريجيكس": "fawltydeps.gitignore_parser.fnmatch_pathname_to_regex",
    "فاولتيديبس_دير_ترافيرسال_ترافيرسال_ستيب": "fawltydeps.dir_traversal.TraversalStep",
    "فاولتيديبس_دير_ترافيرسال_دير_يد": "fawltydeps.dir_traversal.DirId",
    "فاولتيديبس_دير_ترافيرسال_دير_يد_فروم_ابس_مسار": "fawltydeps.dir_traversal.DirId.from_abs_path",
    "فاولتيديبس_دير_ترافيرسال_دير_يد_فروم_مسار": "fawltydeps.dir_traversal.DirId.from_path",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال": "fawltydeps.dir_traversal.DirectoryTraversal",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_أضف": "fawltydeps.dir_traversal.DirectoryTraversal.add",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_استثناء": "fawltydeps.dir_traversal.DirectoryTraversal.exclude",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_استثناء_فروم": "fawltydeps.dir_traversal.DirectoryTraversal.exclude_from",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_ترافيرس": "fawltydeps.dir_traversal.DirectoryTraversal.traverse",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_سكيب_دير": "fawltydeps.dir_traversal.DirectoryTraversal.skip_dir",
    "فاولتيديبس_دير_ترافيرسال_ديريكتوري_ترافيرسال_هل_يكسكلوديد": "fawltydeps.dir_traversal.DirectoryTraversal.is_excluded",
    "فاولتيديبس_سيتينجس_اقرأ_بارسير_تشويك": "fawltydeps.settings.read_parser_choice",
    "فاولتيديبس_سيتينجس_اكتيون": "fawltydeps.settings.Action",
    "فاولتيديبس_سيتينجس_اوتبوت_فورمات": "fawltydeps.settings.OutputFormat",
    "فاولتيديبس_سيتينجس_بارس_مسار_ور_ستدين": "fawltydeps.settings.parse_path_or_stdin",
    "فاولتيديبس_سيتينجس_برينت_تومل_إعداد": "fawltydeps.settings.print_toml_config",
    "فاولتيديبس_سيتينجس_بيبروجيكت_تومل_سيتينجس_ساورك": "fawltydeps.settings.PyprojectTomlSettingsSource",
    "فاولتيديبس_سيتينجس_بيبروجيكت_تومل_سيتينجس_ساورك_جلب_سيكتيون": "fawltydeps.settings.PyprojectTomlSettingsSource.get_section",
    "فاولتيديبس_سيتينجس_سيتينجس": "fawltydeps.settings.Settings",
    "فاولتيديبس_سيتينجس_سيتينجس_إعداد": "fawltydeps.settings.Settings.config",
    "فاولتيديبس_سيتينجس_سيتينجس_إنشاء": "fawltydeps.settings.Settings.create",
    "فاولتيديبس_سيتينجس_ورديريد_ينوم": "fawltydeps.settings.OrderedEnum",
    "فاولتيديبس_كلي_بارسير_ارجبارس_اتحاد_اكتيون": "fawltydeps.cli_parser.ArgparseUnionAction",
    "فاولتيديبس_كلي_بارسير_بوبولات_اوتبوت_فورماتس": "fawltydeps.cli_parser.populate_output_formats",
    "فاولتيديبس_كلي_بارسير_بوبولات_بارسير_اكتيونس": "fawltydeps.cli_parser.populate_parser_actions",
    "فاولتيديبس_كلي_بارسير_بوبولات_بارسير_باثس_خيارات": "fawltydeps.cli_parser.populate_parser_paths_options",
    "فاولتيديبس_كلي_بارسير_بوبولات_بارسير_كونفيجوراتيون": "fawltydeps.cli_parser.populate_parser_configuration",
    "فاولتيديبس_كلي_بارسير_بوبولات_بارسير_وثير_خيارات": "fawltydeps.cli_parser.populate_parser_other_options",
    "فاولتيديبس_كلي_بارسير_بويلد_بارسير": "fawltydeps.cli_parser.build_parser",
    "فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير": "fawltydeps.limited_eval.VariableTracker",
    "فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير_ريسولف": "fawltydeps.limited_eval.VariableTracker.resolve",
    "فاولتيديبس_ليميتيد_يفال_فاريابل_تراكير_يفالوات": "fawltydeps.limited_eval.VariableTracker.evaluate",
    "فاولتيديبس_ليميتيد_يفال_كانوت_ريسولف": "fawltydeps.limited_eval.CannotResolve",
    "فاولتيديبس_مين_اسيجن_يكسيت_كود": "fawltydeps.main.assign_exit_code",
    "فاولتيديبس_مين_اناليسيس": "fawltydeps.main.Analysis",
    "فاولتيديبس_مين_اناليسيس_إنشاء": "fawltydeps.main.Analysis.create",
    "فاولتيديبس_مين_اناليسيس_برينت_جسون": "fawltydeps.main.Analysis.print_json",
    "فاولتيديبس_مين_اناليسيس_برينت_هومان_ريدابل": "fawltydeps.main.Analysis.print_human_readable",
    "فاولتيديبس_مين_اناليسيس_ديكلاريد_ديبس": "fawltydeps.main.Analysis.declared_deps",
    "فاولتيديبس_مين_اناليسيس_ريسولفيد_ديبس": "fawltydeps.main.Analysis.resolved_deps",
    "فاولتيديبس_مين_اناليسيس_ريسولفيرس": "fawltydeps.main.Analysis.resolvers",
    "فاولتيديبس_مين_اناليسيس_ساورسيس": "fawltydeps.main.Analysis.sources",
    "فاولتيديبس_مين_اناليسيس_سوكسيس_ميساج": "fawltydeps.main.Analysis.success_message",
    "فاولتيديبس_مين_اناليسيس_هل_ينابليد": "fawltydeps.main.Analysis.is_enabled",
    "فاولتيديبس_مين_اناليسيس_ونديكلاريد_ديبس": "fawltydeps.main.Analysis.undeclared_deps",
    "فاولتيديبس_مين_اناليسيس_ونوسيد_ديبس": "fawltydeps.main.Analysis.unused_deps",
    "فاولتيديبس_مين_اناليسيس_يمبورتس": "fawltydeps.main.Analysis.imports",
    "فاولتيديبس_مين_برينت_اوتبوت": "fawltydeps.main.print_output",
    "فاولتيديبس_مين_مين": "fawltydeps.main.main",
    "فاولتيديبس_وتيلس_ديرس_بيتوين": "fawltydeps.utils.dirs_between",
    "فاولتيديبس_وتيلس_سيت_باكاجيس": "fawltydeps.utils.site_packages",
    "فاولتيديبس_وتيلس_فيرسيون": "fawltydeps.utils.version",
    "فاولتيديبس_وتيلس_هيد_داتاكلاس_فيلدس": "fawltydeps.utils.hide_dataclass_fields",
    "فاولتيديبس_يكستراكت_ديبس_أول_ابليكابل_بارسير": "fawltydeps.extract_deps.first_applicable_parser",
    "فاولتيديبس_يكستراكت_ديبس_بارس_ساورسيس": "fawltydeps.extract_deps.parse_sources",
    "فاولتيديبس_يكستراكت_ديبس_بارس_ساورك": "fawltydeps.extract_deps.parse_source",
    "فاولتيديبس_يكستراكت_ديبس_بارسينج_ستراتيجي": "fawltydeps.extract_deps.ParsingStrategy",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بويتري_بيبروجيكت_ديبيندينسيس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_poetry_pyproject_dependencies",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيب_621_بيبروجيكت_كونتينتس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_pep621_pyproject_contents",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيب_735_بيبروجيكت_كونتينتس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_pep735_pyproject_contents",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيبروجيكت_تومل": "fawltydeps.extract_deps.pyproject_toml_parser.parse_pyproject_toml",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيبروجيكت_يليمينتس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_pyproject_elements",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_بيكسي_بيبروجيكت_ديبيندينسيس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_pixi_pyproject_dependencies",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_بارس_ديناميك_بيبروجيكت_كونتينتس": "fawltydeps.extract_deps.pyproject_toml_parser.parse_dynamic_pyproject_contents",
    "فاولتيديبس_يكستراكت_ديبس_بيكسي_تومل_بارسير_بارس_بيكسي_تومل": "fawltydeps.extract_deps.pixi_toml_parser.parse_pixi_toml",
    "فاولتيديبس_يكستراكت_ديبس_ريكويريمينتس_بارسير_بارس_ريكويريمينتس_تكست": "fawltydeps.extract_deps.requirements_parser.parse_requirements_txt",
    "فاولتيديبس_يكستراكت_ديبس_ريكويريمينتس_بارسير_بارس_واحد_ريق": "fawltydeps.extract_deps.requirements_parser.parse_one_req",
    "فاولتيديبس_يكستراكت_ديبس_سيتوب_بي_بارسير_بارس_سيتوب_بي": "fawltydeps.extract_deps.setup_py_parser.parse_setup_py",
    "فاولتيديبس_يكستراكت_ديبس_سيتوب_بي_بارسير_ديبيندينسي_بارسينج_خطأ": "fawltydeps.extract_deps.setup_py_parser.DependencyParsingError",
    "فاولتيديبس_يكستراكت_ديبس_سيتوب_كفج_بارسير_بارس_سيتوب_كفج": "fawltydeps.extract_deps.setup_cfg_parser.parse_setup_cfg",
    "فاولتيديبس_يكستراكت_ديبس_فاليدات_ديبس_ساورك": "fawltydeps.extract_deps.validate_deps_source",
    "فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_واحد_كوندا_ديب": "fawltydeps.extract_deps.environment_yml_parser.parse_one_conda_dep",
    "فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_ينفيرونمينت_يمل": "fawltydeps.extract_deps.environment_yml_parser.parse_environment_yml",
    "فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_بارس_ينفيرونمينت_يمل_ديبس": "fawltydeps.extract_deps.environment_yml_parser.parse_environment_yml_deps",
    "فاولتيديبس_يكستراكت_ديبس_ينفيرونمينت_يمل_بارسير_ينفاليد_كوندا_ريكويريمينت": "fawltydeps.extract_deps.environment_yml_parser.InvalidCondaRequirement",
    "فاولتيديبس_يكستراكت_يمبورتس_بارس_بيثون_ملف": "fawltydeps.extract_imports.parse_python_file",
    "فاولتيديبس_يكستراكت_يمبورتس_بارس_ساورسيس": "fawltydeps.extract_imports.parse_sources",
    "فاولتيديبس_يكستراكت_يمبورتس_بارس_ساورك": "fawltydeps.extract_imports.parse_source",
    "فاولتيديبس_يكستراكت_يمبورتس_بارس_كود": "fawltydeps.extract_imports.parse_code",
    "فاولتيديبس_يكستراكت_يمبورتس_بارس_نوتيبوك_ملف": "fawltydeps.extract_imports.parse_notebook_file",
    "فاولتيديبس_يكستراكت_يمبورتس_فاليدات_كود_ساورك": "fawltydeps.extract_imports.validate_code_source",
    "فاولتيديبس_يكستراكت_يمبورتس_ماك_يسورت_إعداد": "fawltydeps.extract_imports.make_isort_config",
}

FAWLTYDEPS_CONSTS = {
    "فاولتيديبس_جيتيجنور_بارسير_SEPS_GROUP": "fawltydeps.gitignore_parser.SEPS_GROUP",
    "فاولتيديبس_جيتيجنور_بارسير_نونسيب": "fawltydeps.gitignore_parser.NONSEP",
    "فاولتيديبس_مين_فيربوس_برومبت": "fawltydeps.main.VERBOSE_PROMPT",
    "فاولتيديبس_مين_ونديكلاريد_DEPS_اوتبوت_بريفيكس": "fawltydeps.main.UNDECLARED_DEPS_OUTPUT_PREFIX",
    "فاولتيديبس_مين_ونوسيد_DEPS_اوتبوت_بريفيكس": "fawltydeps.main.UNUSED_DEPS_OUTPUT_PREFIX",
    "فاولتيديبس_يكستراكت_ديبس_بيبروجيكت_تومل_بارسير_ERROR_ميساج_تيمبلات": "fawltydeps.extract_deps.pyproject_toml_parser.ERROR_MESSAGE_TEMPLATE",
}

IMPORT_MODULES = ['fawltydeps', 'fawltydeps.check', 'fawltydeps.cli_parser', 'fawltydeps.dir_traversal', 'fawltydeps.extract_deps', 'fawltydeps.extract_deps.environment_yml_parser', 'fawltydeps.extract_deps.pixi_toml_parser', 'fawltydeps.extract_deps.pyproject_toml_parser', 'fawltydeps.extract_deps.requirements_parser', 'fawltydeps.extract_deps.setup_cfg_parser', 'fawltydeps.extract_deps.setup_py_parser', 'fawltydeps.extract_imports', 'fawltydeps.gitignore_parser', 'fawltydeps.limited_eval', 'fawltydeps.main', 'fawltydeps.packages', 'fawltydeps.settings', 'fawltydeps.traverse_project', 'fawltydeps.types', 'fawltydeps.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fawltydeps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAWLTYDEPS_HELP = [
    "# fawltydeps - مكتبة fawltydeps للغة APL",
]

_FAWLTYDEPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fawltydeps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAWLTYDEPS_CONSTS:
        return FAWLTYDEPS_CONSTS[word]
    if word in FAWLTYDEPS_FUNCS:
        return FAWLTYDEPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAWLTYDEPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAWLTYDEPS_TOKEN.sub(_fawltydeps_replace, text)
