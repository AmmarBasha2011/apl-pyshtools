"""مولّد تلقائياً — مكتبة pyshtools لـ APL.

مكتبة pyshtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyshtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSHTOOLS_FUNCS = {
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_دوّر_ريل_كويف": "pyshtools.backends.ducc0_wrapper.SHRotateRealCoef",
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_دوّر_كومبليكس_كويف": "pyshtools.backends.ducc0_wrapper.SHRotateComplexCoef",
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_يكسباند_DH": "pyshtools.backends.ducc0_wrapper.SHExpandDH",
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_يكسباند_DHC": "pyshtools.backends.ducc0_wrapper.SHExpandDHC",
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_يكسباند_GLQ": "pyshtools.backends.ducc0_wrapper.SHExpandGLQ",
    "بيشتولس_باكيندس_دوك_0_غلاف_SH_يكسباند_GLQC": "pyshtools.backends.ducc0_wrapper.SHExpandGLQC",
    "بيشتولس_باكيندس_دوك_0_غلاف_افيلابل": "pyshtools.backends.ducc0_wrapper.available",
    "بيشتولس_باكيندس_دوك_0_غلاف_ضبط_نثريدس": "pyshtools.backends.ducc0_wrapper.set_nthreads",
    "بيشتولس_باكيندس_دوك_0_غلاف_ماك_جرادينت_DH": "pyshtools.backends.ducc0_wrapper.MakeGradientDH",
    "بيشتولس_باكيندس_دوك_0_غلاف_ماك_جريد_DH": "pyshtools.backends.ducc0_wrapper.MakeGridDH",
    "بيشتولس_باكيندس_دوك_0_غلاف_ماك_جريد_DHC": "pyshtools.backends.ducc0_wrapper.MakeGridDHC",
    "بيشتولس_باكيندس_دوك_0_غلاف_ماك_جريد_GLQ": "pyshtools.backends.ducc0_wrapper.MakeGridGLQ",
    "بيشتولس_باكيندس_دوك_0_غلاف_ماك_جريد_GLQC": "pyshtools.backends.ducc0_wrapper.MakeGridGLQC",
    "بيشتولس_باكيندس_شتولس_SH_تولس_خطأ": "pyshtools.backends.shtools.SHToolsError",
    "بيشتولس_داتاسيتس_بسيتش_شيبارد_2017_شاب": "pyshtools.datasets.Psyche.Shepard2017_shape",
    "بيشتولس_داتاسيتس_بسيتش_شيبارد_2021_شاب": "pyshtools.datasets.Psyche.Shepard2021_shape",
    "بيشتولس_داتاسيتس_تيتان_دورانت_2019_جرافيتي": "pyshtools.datasets.Titan.Durante2019_gravity",
    "بيشتولس_داتاسيتس_تيتان_كورليس_2017_شاب": "pyshtools.datasets.Titan.Corlies2017_shape",
    "بيشتولس_داتاسيتس_تيتان_ميتري_2014_شاب": "pyshtools.datasets.Titan.Mitri2014_shape",
    "بيشتولس_داتاسيتس_جانيميد_انديرسون_1996_1": "pyshtools.datasets.Ganymede.Anderson1996_1",
    "بيشتولس_داتاسيتس_جانيميد_انديرسون_1996_2": "pyshtools.datasets.Ganymede.Anderson1996_2",
    "بيشتولس_داتاسيتس_جانيميد_جانيميد_2022": "pyshtools.datasets.Ganymede.Ganymede2022",
    "بيشتولس_داتاسيتس_جوبيتير_كاسبي_2023_جرافيتي": "pyshtools.datasets.Jupiter.Kaspi2023_gravity",
    "بيشتولس_داتاسيتس_ساتورن_جاكوبسون_2022_جرافيتي": "pyshtools.datasets.Saturn.Jacobson2022_gravity",
    "بيشتولس_داتاسيتس_سيريس_DLR_SPG_شاب": "pyshtools.datasets.Ceres.DLR_SPG_shape",
    "بيشتولس_داتاسيتس_سيريس_JPL_SPC_شاب": "pyshtools.datasets.Ceres.JPL_SPC_shape",
    "بيشتولس_داتاسيتس_سيريس_سيريس18د": "pyshtools.datasets.Ceres.CERES18D",
    "بيشتولس_داتاسيتس_سيريس_سيريس70": "pyshtools.datasets.Ceres.CERES70E",
    "بيشتولس_داتاسيتس_فيستا_DLR_SPG_شاب": "pyshtools.datasets.Vesta.DLR_SPG_shape",
    "بيشتولس_داتاسيتس_فيستا_فيستا20ه": "pyshtools.datasets.Vesta.VESTA20H",
    "بيشتولس_داتاسيتس_فينوس_فينوس_توبو_719": "pyshtools.datasets.Venus.VenusTopo719",
    "بيشتولس_داتاسيتس_فينوس_مجنب180و": "pyshtools.datasets.Venus.MGNP180U",
    "بيشتولس_داتاسيتس_فينوس_هيستوريكال_شاب_شتجف360ا01": "pyshtools.datasets.Venus.historical.shape.SHTJV360A01",
    "بيشتولس_داتاسيتس_فينوس_هيستوريكال_شاب_شتجف360ا02": "pyshtools.datasets.Venus.historical.shape.SHTJV360A02",
    "بيشتولس_داتاسيتس_كاليستو_انديرسون_2001": "pyshtools.datasets.Callisto.Anderson2001",
    "بيشتولس_داتاسيتس_مارس_GMM3": "pyshtools.datasets.Mars.GMM3",
    "بيشتولس_داتاسيتس_مارس_GMM3_RM1_1E0": "pyshtools.datasets.Mars.GMM3_RM1_1E0",
    "بيشتولس_داتاسيتس_مارس_MOLA_شاب": "pyshtools.datasets.Mars.MOLA_shape",
    "بيشتولس_داتاسيتس_مارس_بين2025": "pyshtools.datasets.Mars.PINN2025",
    "بيشتولس_داتاسيتس_مارس_لانجليس_2019": "pyshtools.datasets.Mars.Langlais2019",
    "بيشتولس_داتاسيتس_مارس_مرو120ف": "pyshtools.datasets.Mars.MRO120F",
    "بيشتولس_داتاسيتس_مارس_مورستشهاوسير_2014": "pyshtools.datasets.Mars.Morschhauser2014",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_جمرو95ا": "pyshtools.datasets.Mars.historical.gravity.GGMRO95A",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_مرو10ب": "pyshtools.datasets.Mars.historical.gravity.MRO110B",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_مرو10ب2": "pyshtools.datasets.Mars.historical.gravity.MRO110B2",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_مرو10ك": "pyshtools.datasets.Mars.historical.gravity.MRO110C",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_مرو120د": "pyshtools.datasets.Mars.historical.gravity.MRO120D",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_جرافيتي_مرو95ا": "pyshtools.datasets.Mars.historical.gravity.MRO95A",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_شاب_مارس_توبو_2600": "pyshtools.datasets.Mars.historical.shape.MarsTopo2600",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_شاب_مارس_توبو_719": "pyshtools.datasets.Mars.historical.shape.MarsTopo719",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_ماجنيتيك_FSU50": "pyshtools.datasets.Mars.historical.magnetic.FSU50",
    "بيشتولس_داتاسيتس_مارس_هيستوريكال_ماجنيتيك_FSU90": "pyshtools.datasets.Mars.historical.magnetic.FSU90",
    "بيشتولس_داتاسيتس_مون_LDEM_شاب_با": "pyshtools.datasets.Moon.LDEM_shape_pa",
    "بيشتولس_داتاسيتس_مون_LOLA_شاب": "pyshtools.datasets.Moon.LOLA_shape",
    "بيشتولس_داتاسيتس_مون_T2015_449": "pyshtools.datasets.Moon.T2015_449",
    "بيشتولس_داتاسيتس_مون_جرجم120ب": "pyshtools.datasets.Moon.GRGM1200B",
    "بيشتولس_داتاسيتس_مون_جرجم120ب_RM1_1E0": "pyshtools.datasets.Moon.GRGM1200B_RM1_1E0",
    "بيشتولس_داتاسيتس_مون_جرجم90ك": "pyshtools.datasets.Moon.GRGM900C",
    "بيشتولس_داتاسيتس_مون_جل090د": "pyshtools.datasets.Moon.GL0900D",
    "بيشتولس_داتاسيتس_مون_جل150": "pyshtools.datasets.Moon.GL1500E",
    "بيشتولس_داتاسيتس_مون_جل180ف": "pyshtools.datasets.Moon.GL1800F",
    "بيشتولس_داتاسيتس_مون_رافات_2020": "pyshtools.datasets.Moon.Ravat2020",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_جرافيتي_GLGM2": "pyshtools.datasets.Moon.historical.gravity.GLGM2",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_جرافيتي_GLGM3": "pyshtools.datasets.Moon.historical.gravity.GLGM3",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_جرافيتي_سجم10ي": "pyshtools.datasets.Moon.historical.gravity.SGM100I",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_جرافيتي_لب165ب": "pyshtools.datasets.Moon.historical.gravity.LP165P",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_شاب_LOLA_شاب_با": "pyshtools.datasets.Moon.historical.shape.LOLA_shape_pa",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_شاب_جلتم2ب": "pyshtools.datasets.Moon.historical.shape.GLTM2B",
    "بيشتولس_داتاسيتس_مون_هيستوريكال_شاب_مون_توبو_2600_ب": "pyshtools.datasets.Moon.historical.shape.MoonTopo2600p",
    "بيشتولس_داتاسيتس_ميركوري_USGS_SPG_شاب": "pyshtools.datasets.Mercury.USGS_SPG_shape",
    "بيشتولس_داتاسيتس_ميركوري_جتميس150": "pyshtools.datasets.Mercury.GTMES150",
    "بيشتولس_داتاسيتس_ميركوري_جميس10ف08": "pyshtools.datasets.Mercury.GGMES100V08",
    "بيشتولس_داتاسيتس_ميركوري_جميس160ا": "pyshtools.datasets.Mercury.JGMESS160A",
    "بيشتولس_داتاسيتس_ميركوري_جميس160ا_ACCEL": "pyshtools.datasets.Mercury.JGMESS160A_ACCEL",
    "بيشتولس_داتاسيتس_ميركوري_جميس160ا_توبوسيج": "pyshtools.datasets.Mercury.JGMESS160A_TOPOSIG",
    "بيشتولس_داتاسيتس_نيبتون_جاكوبسون_2009_جرافيتي": "pyshtools.datasets.Neptune.Jacobson2009_gravity",
    "بيشتولس_داتاسيتس_ورانوس_جاكوبسون_2014_جرافيتي": "pyshtools.datasets.Uranus.Jacobson2014_gravity",
    "بيشتولس_داتاسيتس_يرث_EIGEN_6C4": "pyshtools.datasets.Earth.EIGEN_6C4",
    "بيشتولس_داتاسيتس_يرث_EIGEN_GRGS_RL04_MEAN_FIELD": "pyshtools.datasets.Earth.EIGEN_GRGS_RL04_MEAN_FIELD",
    "بيشتولس_داتاسيتس_يرث_IGRF_13": "pyshtools.datasets.Earth.IGRF_13",
    "بيشتولس_داتاسيتس_يرث_NGDC_720_V3": "pyshtools.datasets.Earth.NGDC_720_V3",
    "بيشتولس_داتاسيتس_يرث_SWARM_MLI_2D_0501": "pyshtools.datasets.Earth.SWARM_MLI_2D_0501",
    "بيشتولس_داتاسيتس_يرث_ثيباولت_2021": "pyshtools.datasets.Earth.Thebault2021",
    "بيشتولس_داتاسيتس_يرث_جم05ك": "pyshtools.datasets.Earth.GGM05C",
    "بيشتولس_داتاسيتس_يرث_جوكو06س": "pyshtools.datasets.Earth.GOCO06S",
    "بيشتولس_داتاسيتس_يرث_كسجم2019": "pyshtools.datasets.Earth.XGM2019E",
    "بيشتولس_داتاسيتس_يرث_ودمام2_800": "pyshtools.datasets.Earth.WDMAM2_800",
    "بيشتولس_داتاسيتس_يرث_يجم208": "pyshtools.datasets.Earth.EGM2008",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_توبو_باثي": "pyshtools.datasets.Earth.Earth2012.topo_bathy",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_توبو_باثي_بيد": "pyshtools.datasets.Earth.Earth2012.topo_bathy_bed",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_توبو_ير": "pyshtools.datasets.Earth.Earth2012.topo_air",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_ريت": "pyshtools.datasets.Earth.Earth2012.ret",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_شاب_باثي": "pyshtools.datasets.Earth.Earth2012.shape_bathy",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_شاب_باثي_بيد": "pyshtools.datasets.Earth.Earth2012.shape_bathy_bed",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_شاب_ريت": "pyshtools.datasets.Earth.Earth2012.shape_ret",
    "بيشتولس_داتاسيتس_يرث_يرث_2012_شاب_ير": "pyshtools.datasets.Earth.Earth2012.shape_air",
    "بيشتولس_داتاسيتس_يرث_يرث_2014_بيدروك": "pyshtools.datasets.Earth.Earth2014.bedrock",
    "بيشتولس_داتاسيتس_يرث_يرث_2014_تبي": "pyshtools.datasets.Earth.Earth2014.tbi",
    "بيشتولس_داتاسيتس_يرث_يرث_2014_ريت": "pyshtools.datasets.Earth.Earth2014.ret",
    "بيشتولس_داتاسيتس_يرث_يرث_2014_سورفاك": "pyshtools.datasets.Earth.Earth2014.surface",
    "بيشتولس_داتاسيتس_يرث_يرث_2014_يك": "pyshtools.datasets.Earth.Earth2014.ice",
    "بيشتولس_داتاسيتس_يروس_NLR_شاب": "pyshtools.datasets.Eros.NLR_shape",
    "بيشتولس_داتاسيتس_يروس_SPC_شاب": "pyshtools.datasets.Eros.SPC_shape",
    "بيشتولس_داتاسيتس_يروس_جي15ا01": "pyshtools.datasets.Eros.JGE15A01",
    "بيشتولس_داتاسيتس_ينسيلادوس_JPL_SPC_شاب": "pyshtools.datasets.Enceladus.JPL_SPC_shape",
    "بيشتولس_داتاسيتس_ينسيلادوس_بارك_2024_جرافيتي": "pyshtools.datasets.Enceladus.Park2024_gravity",
    "بيشتولس_داتاسيتس_ينسيلادوس_يس_2014_جرافيتي": "pyshtools.datasets.Enceladus.Iess2014_gravity",
    "بيشتولس_داتاسيتس_يو_انديرسون_2001": "pyshtools.datasets.Io.Anderson2001",
    "بيشتولس_داتاسيتس_يوروبا_انديرسون_1998": "pyshtools.datasets.Europa.Anderson1998",
    "بيشتولس_دوّر_ينجيكت_باكيند_سبيسيفيك_فونكتيونس_فور_دوّر": "pyshtools.rotate.inject_backend_specific_functions_for_rotate",
    "بيشتولس_يكسباند_ينجيكت_باكيند_سبيسيفيك_فونكتيونس_فور_يكسباند": "pyshtools.expand.inject_backend_specific_functions_for_expand",
}

PYSHTOOLS_CONSTS = {
}

IMPORT_MODULES = ['pyshtools', 'pyshtools.backends.backends', 'pyshtools.backends.ducc0_wrapper', 'pyshtools.backends.shtools', 'pyshtools.datasets.Callisto', 'pyshtools.datasets.Ceres', 'pyshtools.datasets.Earth', 'pyshtools.datasets.Earth.Earth2012', 'pyshtools.datasets.Earth.Earth2014', 'pyshtools.datasets.Enceladus', 'pyshtools.datasets.Eros', 'pyshtools.datasets.Europa', 'pyshtools.datasets.Ganymede', 'pyshtools.datasets.Io', 'pyshtools.datasets.Jupiter', 'pyshtools.datasets.Mars', 'pyshtools.datasets.Mars.historical.gravity', 'pyshtools.datasets.Mars.historical.magnetic', 'pyshtools.datasets.Mars.historical.shape', 'pyshtools.datasets.Mercury', 'pyshtools.datasets.Moon', 'pyshtools.datasets.Moon.historical.gravity', 'pyshtools.datasets.Moon.historical.shape', 'pyshtools.datasets.Neptune', 'pyshtools.datasets.Psyche', 'pyshtools.datasets.Saturn', 'pyshtools.datasets.Titan', 'pyshtools.datasets.Uranus', 'pyshtools.datasets.Venus', 'pyshtools.datasets.Venus.historical.shape', 'pyshtools.datasets.Vesta', 'pyshtools.expand', 'pyshtools.expand.sh_least_squares', 'pyshtools.expand.spharm_functions', 'pyshtools.gravmag.mag_spectrum', 'pyshtools.legendre.legendre_functions', 'pyshtools.rotate', 'pyshtools.shclasses.shcoeffs', 'pyshtools.shclasses.shgeoid', 'pyshtools.shclasses.shgradient', 'pyshtools.shclasses.shgravcoeffs', 'pyshtools.shclasses.shgravgrid', 'pyshtools.shclasses.shgrid', 'pyshtools.shclasses.shmagcoeffs', 'pyshtools.shclasses.shmaggrid', 'pyshtools.shclasses.shtensor', 'pyshtools.shclasses.shwindow', 'pyshtools.shclasses.slepian', 'pyshtools.shclasses.slepiancoeffs', 'pyshtools.shio.bshc', 'pyshtools.shio.convert', 'pyshtools.shio.dov', 'pyshtools.shio.icgem', 'pyshtools.shio.read_igrf', 'pyshtools.shio.shtools', 'pyshtools.shio.yilm_index_vector', 'pyshtools.spectralanalysis.cross_spectrum', 'pyshtools.spectralanalysis.spectrum', 'pyshtools.utils.figstyle']
IMPORT_CHECK = r"(?<![\w.])(?:pyshtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSHTOOLS_HELP = [
    "# pyshtools - مكتبة pyshtools للغة APL",
]

_PYSHTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyshtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSHTOOLS_CONSTS:
        return PYSHTOOLS_CONSTS[word]
    if word in PYSHTOOLS_FUNCS:
        return PYSHTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSHTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSHTOOLS_TOKEN.sub(_pyshtools_replace, text)
