"""مولّد تلقائياً — مكتبة qmllib لـ APL.

مكتبة qmllib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qmllib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QMLLIB_FUNCS = {
    "قمليب_ريبريسينتاتيونس_بوب_جلب_اسيز": "qmllib.representations.bob.get_asize",
    "قمليب_ريبريسينتاتيونس_بوب_جلب_ناتيبيس": "qmllib.representations.bob.get_natypes",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جلب_سلاتم_مبتيبيس": "qmllib.representations.representations.get_slatm_mbtypes",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_اكسف": "qmllib.representations.representations.generate_acsf",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_بوب": "qmllib.representations.representations.generate_bob",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_سلاتم": "qmllib.representations.representations.generate_slatm",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_فتشل_19": "qmllib.representations.representations.generate_fchl19",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_كاولومب_ماتريكس": "qmllib.representations.representations.generate_coulomb_matrix",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_كاولومب_ماتريكس_اتوميك": "qmllib.representations.representations.generate_coulomb_matrix_atomic",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_جينيرات_كاولومب_ماتريكس_يجينفالوي": "qmllib.representations.representations.generate_coulomb_matrix_eigenvalue",
    "قمليب_ريبريسينتاتيونس_ريبريسينتاتيونس_فيكتور_إلى_ماتريكس": "qmllib.representations.representations.vector_to_matrix",
    "قمليب_ريبريسينتاتيونس_سلاتم_جلب_بو": "qmllib.representations.slatm.get_boa",
    "قمليب_ريبريسينتاتيونس_سلاتم_جلب_سبوب": "qmllib.representations.slatm.get_sbop",
    "قمليب_ريبريسينتاتيونس_سلاتم_جلب_سبوت": "qmllib.representations.slatm.get_sbot",
    "قمليب_ريبريسينتاتيونس_سلاتم_حدّث_م": "qmllib.representations.slatm.update_m",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_ريبريسينتاتيونس_جينيرات_فتشل_18": "qmllib.representations.fchl.fchl_representations.generate_fchl18",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_ريبريسينتاتيونس_جينيرات_فتشل_18_ديسبلاسيد": "qmllib.representations.fchl.fchl_representations.generate_fchl18_displaced",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_ريبريسينتاتيونس_جينيرات_فتشل_18_ديسبلاسيد_5_بوينت": "qmllib.representations.fchl.fchl_representations.generate_fchl18_displaced_5point",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_ريبريسينتاتيونس_جينيرات_فتشل_18_يليكتريك_فيلد": "qmllib.representations.fchl.fchl_representations.generate_fchl18_electric_field",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_اتوميك_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_atomic_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_اتوميك_لوكال_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_atomic_local_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_اتوميك_متماثل_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_atomic_symmetric_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_جلوبال_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_global_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_جلوبال_متماثل_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_global_symmetric_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_لوكال_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_local_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_سكالار_كيرنيلس_جلب_لوكال_متماثل_كيرنيلس": "qmllib.representations.fchl.fchl_scalar_kernels.get_local_symmetric_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_اتوميك_لوكال_جرادينت_5_بوينت_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_atomic_local_gradient_5point_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_اتوميك_لوكال_جرادينت_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_atomic_local_gradient_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_جاوسيان_بروسيس_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_gaussian_process_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_فورك_الفاس": "qmllib.representations.fchl.fchl_force_kernels.get_force_alphas",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_لوكال_جرادينت_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_local_gradient_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_لوكال_متماثل_هيسيان_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_local_symmetric_hessian_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_فورك_كيرنيلس_جلب_لوكال_هيسيان_كيرنيلس": "qmllib.representations.fchl.fchl_force_kernels.get_local_hessian_kernels",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_بيسيل_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_bessel_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_جاوسيان_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_gaussian_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_سيجمويد_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_sigmoid_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_كاوتشي_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_cauchy_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_كثير_حدود_2_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_polynomial2_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_كثير_حدود_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_polynomial_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_كيرنيل_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_kernel_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_ل_2_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_l2_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_لينير_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_linear_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_ماتيرن_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_matern_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_مولتيكوادراتيك_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_multiquadratic_parameters",
    "قمليب_ريبريسينتاتيونس_فتشل_فتشل_كيرنيل_فونكتيونس_جلب_ينفيرس_مولتيكوادراتيك_باراميتيرس": "qmllib.representations.fchl.fchl_kernel_functions.get_inverse_multiquadratic_parameters",
    "قمليب_سولفيرس_بكف_سولف": "qmllib.solvers.bkf_solve",
    "قمليب_سولفيرس_بكف_ينفيرت": "qmllib.solvers.bkf_invert",
    "قمليب_سولفيرس_تشو_سولف": "qmllib.solvers.cho_solve",
    "قمليب_سولفيرس_تشو_ينفيرت": "qmllib.solvers.cho_invert",
    "قمليب_سولفيرس_سفد_سولف": "qmllib.solvers.svd_solve",
    "قمليب_سولفيرس_شرط_رقم": "qmllib.solvers.condition_number",
    "قمليب_سولفيرس_قرلق_سولف": "qmllib.solvers.qrlq_solve",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_اتوميك_لوكال_جرادينت_كيرنيل": "qmllib.kernels.gradient_kernels.get_atomic_local_gradient_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_اتوميك_لوكال_كيرنيل": "qmllib.kernels.gradient_kernels.get_atomic_local_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_جب_كيرنيل": "qmllib.kernels.gradient_kernels.get_gp_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_جدمل_كيرنيل": "qmllib.kernels.gradient_kernels.get_gdml_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_جلوبال_كيرنيل": "qmllib.kernels.gradient_kernels.get_global_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_لوكال_جرادينت_كيرنيل": "qmllib.kernels.gradient_kernels.get_local_gradient_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_لوكال_كيرنيل": "qmllib.kernels.gradient_kernels.get_local_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_لوكال_كيرنيلس": "qmllib.kernels.gradient_kernels.get_local_kernels",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_لوكال_متماثل_كيرنيل": "qmllib.kernels.gradient_kernels.get_local_symmetric_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_لوكال_متماثل_كيرنيلس": "qmllib.kernels.gradient_kernels.get_local_symmetric_kernels",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_متماثل_جب_كيرنيل": "qmllib.kernels.gradient_kernels.get_symmetric_gp_kernel",
    "قمليب_كيرنيلس_جرادينت_كيرنيلس_جلب_متماثل_جدمل_كيرنيل": "qmllib.kernels.gradient_kernels.get_symmetric_gdml_kernel",
    "قمليب_كيرنيلس_ديستانك_ب_ديستانك": "qmllib.kernels.distance.p_distance",
    "قمليب_كيرنيلس_ديستانك_ل_2_ديستانك": "qmllib.kernels.distance.l2_distance",
    "قمليب_كيرنيلس_ديستانك_مانهاتان_ديستانك": "qmllib.kernels.distance.manhattan_distance",
    "قمليب_كيرنيلس_كيرنيلس_جاوسيان_كيرنيل": "qmllib.kernels.kernels.gaussian_kernel",
    "قمليب_كيرنيلس_كيرنيلس_جاوسيان_كيرنيل_متماثل": "qmllib.kernels.kernels.gaussian_kernel_symmetric",
    "قمليب_كيرنيلس_كيرنيلس_جلب_لوكال_كيرنيلس_جاوسيان": "qmllib.kernels.kernels.get_local_kernels_gaussian",
    "قمليب_كيرنيلس_كيرنيلس_جلب_لوكال_كيرنيلس_لابلاسيان": "qmllib.kernels.kernels.get_local_kernels_laplacian",
    "قمليب_كيرنيلس_كيرنيلس_سارجان_كيرنيل": "qmllib.kernels.kernels.sargan_kernel",
    "قمليب_كيرنيلس_كيرنيلس_كبكا": "qmllib.kernels.kernels.kpca",
    "قمليب_كيرنيلس_كيرنيلس_لابلاسيان_كيرنيل": "qmllib.kernels.kernels.laplacian_kernel",
    "قمليب_كيرنيلس_كيرنيلس_لابلاسيان_كيرنيل_متماثل": "qmllib.kernels.kernels.laplacian_kernel_symmetric",
    "قمليب_كيرنيلس_كيرنيلس_لينير_كيرنيل": "qmllib.kernels.kernels.linear_kernel",
    "قمليب_كيرنيلس_كيرنيلس_ماتيرن_كيرنيل": "qmllib.kernels.kernels.matern_kernel",
    "قمليب_كيرنيلس_كيرنيلس_واسيرستين_كيرنيل": "qmllib.kernels.kernels.wasserstein_kernel",
    "قمليب_وتيلس_التشيمي_Q_نوم_ديستانك": "qmllib.utils.alchemy.QNum_distance",
    "قمليب_وتيلس_التشيمي_بيريوديك_ديستانك": "qmllib.utils.alchemy.periodic_distance",
    "قمليب_وتيلس_التشيمي_جلب_التشيمي": "qmllib.utils.alchemy.get_alchemy",
    "قمليب_وتيلس_التشيمي_جين_Q_نوم_ديستانسيس": "qmllib.utils.alchemy.gen_QNum_distances",
    "قمليب_وتيلس_التشيمي_جين_بد": "qmllib.utils.alchemy.gen_pd",
    "قمليب_وتيلس_التشيمي_جين_كوستوم": "qmllib.utils.alchemy.gen_custom",
    "قمليب_وتيلس_كسيز_فورمات_اقرأ_كسيز": "qmllib.utils.xyz_format.read_xyz",
    "قمليب_وتيلس_ينفيرونمينت_مانيبولاتيون_مكل_جلب_نوم_ثريدس": "qmllib.utils.environment_manipulation.mkl_get_num_threads",
    "قمليب_وتيلس_ينفيرونمينت_مانيبولاتيون_مكل_ريسيت_نوم_ثريدس": "qmllib.utils.environment_manipulation.mkl_reset_num_threads",
    "قمليب_وتيلس_ينفيرونمينت_مانيبولاتيون_مكل_ضبط_نوم_ثريدس": "qmllib.utils.environment_manipulation.mkl_set_num_threads",
    "قمليب_وتيلس_ينفيرونمينت_مانيبولاتيون_موديفيد_ينفيرون": "qmllib.utils.environment_manipulation.modified_environ",
}

QMLLIB_CONSTS = {
}

IMPORT_MODULES = ['qmllib', 'qmllib.kernels.distance', 'qmllib.kernels.gradient_kernels', 'qmllib.kernels.kernels', 'qmllib.representations.bob', 'qmllib.representations.fchl.fchl_force_kernels', 'qmllib.representations.fchl.fchl_kernel_functions', 'qmllib.representations.fchl.fchl_representations', 'qmllib.representations.fchl.fchl_scalar_kernels', 'qmllib.representations.representations', 'qmllib.representations.slatm', 'qmllib.solvers', 'qmllib.utils.alchemy', 'qmllib.utils.environment_manipulation', 'qmllib.utils.xyz_format']
IMPORT_CHECK = r"(?<![\w.])(?:qmllib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QMLLIB_HELP = [
    "# qmllib - مكتبة qmllib للغة APL",
]

_QMLLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qmllib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QMLLIB_CONSTS:
        return QMLLIB_CONSTS[word]
    if word in QMLLIB_FUNCS:
        return QMLLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QMLLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QMLLIB_TOKEN.sub(_qmllib_replace, text)
