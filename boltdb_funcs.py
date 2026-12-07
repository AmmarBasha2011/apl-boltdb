"""مولّد تلقائياً — مكتبة boltdb لـ APL.

مكتبة boltdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boltdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOLTDB_FUNCS = {
    "بولتدب_باج_باج": "boltdb.page.Page",
    "بولتدب_باج_باج_اكتب_هيدير": "boltdb.page.Page.write_header",
    "بولتدب_باج_باج_اكتب_يدس": "boltdb.page.Page.write_ids",
    "بولتدب_باج_باج_اكتب_ينوديس": "boltdb.page.Page.write_inodes",
    "بولتدب_باج_باج_برانتش_يليمس": "boltdb.page.Page.branch_elems",
    "بولتدب_باج_باج_فروم_بيانات": "boltdb.page.page_from_data",
    "بولتدب_باج_باج_فري_يدس": "boltdb.page.Page.free_ids",
    "بولتدب_باج_باج_ليف_يليمس": "boltdb.page.Page.leaf_elems",
    "بولتدب_باج_باج_هل_ليف": "boltdb.page.Page.is_leaf",
    "بولتدب_بوكيت_بوكيت": "boltdb.bucket.Bucket",
    "بولتدب_بوكيت_بوكيت_إنشاء_بوكيت": "boltdb.bucket.Bucket.create_bucket",
    "بولتدب_بوكيت_بوكيت_احذف": "boltdb.bucket.Bucket.delete",
    "بولتدب_بوكيت_بوكيت_احذف_بوكيت": "boltdb.bucket.Bucket.delete_bucket",
    "بولتدب_بوكيت_بوكيت_باج_نود": "boltdb.bucket.Bucket.page_node",
    "بولتدب_بوكيت_بوكيت_بوت": "boltdb.bucket.Bucket.put",
    "بولتدب_بوكيت_بوكيت_بوكيت": "boltdb.bucket.Bucket.bucket",
    "بولتدب_بوكيت_بوكيت_جلب": "boltdb.bucket.Bucket.get",
    "بولتدب_بوكيت_بوكيت_ريبالانك": "boltdb.bucket.Bucket.rebalance",
    "بولتدب_بوكيت_بوكيت_سبيل": "boltdb.bucket.Bucket.spill",
    "بولتدب_بوكيت_بوكيت_كورسور": "boltdb.bucket.Bucket.cursor",
    "بولتدب_بوكيت_بوكيت_نود": "boltdb.bucket.Bucket.node",
    "بولتدب_بوكيت_بوكيت_ينلين_قيمة": "boltdb.bucket.Bucket.inline_value",
    "بولتدب_بوكيت_بوكيت_ينلينيبل": "boltdb.bucket.Bucket.inlineable",
    "بولتدب_تكس_تكس": "boltdb.tx.Tx",
    "بولتدب_تكس_تكس_أغلق": "boltdb.tx.Tx.close",
    "بولتدب_تكس_تكس_إنشاء_بوكيت": "boltdb.tx.Tx.create_bucket",
    "بولتدب_تكس_تكس_احذف_بوكيت": "boltdb.tx.Tx.delete_bucket",
    "بولتدب_تكس_تكس_اكتب": "boltdb.tx.Tx.write",
    "بولتدب_تكس_تكس_اكتب_ميتا": "boltdb.tx.Tx.write_meta",
    "بولتدب_تكس_تكس_الوكات": "boltdb.tx.Tx.allocate",
    "بولتدب_تكس_تكس_باج": "boltdb.tx.Tx.page",
    "بولتدب_تكس_تكس_بوكيت": "boltdb.tx.Tx.bucket",
    "بولتدب_تكس_تكس_حجم": "boltdb.tx.Tx.size",
    "بولتدب_تكس_تكس_كورسور": "boltdb.tx.Tx.cursor",
    "بولتدب_تكس_تكس_كوميت": "boltdb.tx.Tx.commit",
    "بولتدب_تكس_تكس_كوميت_فريليست": "boltdb.tx.Tx.commit_freelist",
    "بولتدب_تكس_تكس_يد": "boltdb.tx.Tx.id",
    "بولتدب_دب_بولت_DB": "boltdb.db.BoltDB",
    "بولتدب_دب_بولت_DB_أغلق": "boltdb.db.BoltDB.close",
    "بولتدب_دب_بولت_DB_الوكات": "boltdb.db.BoltDB.allocate",
    "بولتدب_دب_بولت_DB_باج": "boltdb.db.BoltDB.page",
    "بولتدب_دب_بولت_DB_بداية": "boltdb.db.BoltDB.begin",
    "بولتدب_دب_بولت_DB_حدّث": "boltdb.db.BoltDB.update",
    "بولتدب_دب_بولت_DB_عرض": "boltdb.db.BoltDB.view",
    "بولتدب_دب_بولت_DB_ميتا": "boltdb.db.BoltDB.meta",
    "بولتدب_رولوك_RW_قفل": "boltdb.rwlock.RWLock",
    "بولتدب_رولوك_RW_قفل_ر_اكوير": "boltdb.rwlock.RWLock.r_acquire",
    "بولتدب_رولوك_RW_قفل_ر_ريليس": "boltdb.rwlock.RWLock.r_release",
    "بولتدب_رولوك_RW_قفل_و_اكوير": "boltdb.rwlock.RWLock.w_acquire",
    "بولتدب_رولوك_RW_قفل_و_ريليس": "boltdb.rwlock.RWLock.w_release",
    "بولتدب_فريليست_فري_قائمة": "boltdb.freelist.FreeList",
    "بولتدب_فريليست_فري_قائمة_اقرأ": "boltdb.freelist.FreeList.read",
    "بولتدب_فريليست_فري_قائمة_اكتب": "boltdb.freelist.FreeList.write",
    "بولتدب_فريليست_فري_قائمة_الوكات": "boltdb.freelist.FreeList.allocate",
    "بولتدب_فريليست_فري_قائمة_الوكات_جديد": "boltdb.freelist.FreeList.allocate_new",
    "بولتدب_فريليست_فري_قائمة_بيندينج_عدد": "boltdb.freelist.FreeList.pending_count",
    "بولتدب_فريليست_فري_قائمة_حجم": "boltdb.freelist.FreeList.size",
    "بولتدب_فريليست_فري_قائمة_رولباك": "boltdb.freelist.FreeList.rollback",
    "بولتدب_فريليست_فري_قائمة_عدد": "boltdb.freelist.FreeList.count",
    "بولتدب_فريليست_فري_قائمة_فري": "boltdb.freelist.FreeList.free",
    "بولتدب_فريليست_فري_قائمة_فري_عدد": "boltdb.freelist.FreeList.free_count",
    "بولتدب_كورسور_كورسور": "boltdb.cursor.Cursor",
    "بولتدب_كورسور_كورسور_آخر": "boltdb.cursor.Cursor.last",
    "بولتدب_كورسور_كورسور_أول": "boltdb.cursor.Cursor.first",
    "بولتدب_كورسور_كورسور_ابحث": "boltdb.cursor.Cursor.seek",
    "بولتدب_كورسور_كورسور_التالي": "boltdb.cursor.Cursor.next",
    "بولتدب_كورسور_كورسور_بريف": "boltdb.cursor.Cursor.prev",
    "بولتدب_كورسور_كورسور_مفتاح_قيمة": "boltdb.cursor.Cursor.key_value",
    "بولتدب_كورسور_كورسور_نود": "boltdb.cursor.Cursor.node",
    "بولتدب_كورسور_يليم_ريف": "boltdb.cursor.ElemRef",
    "بولتدب_كورسور_يليم_ريف_عدد": "boltdb.cursor.ElemRef.count",
    "بولتدب_كورسور_يليم_ريف_هل_ليف": "boltdb.cursor.ElemRef.is_leaf",
    "بولتدب_نود_نود": "boltdb.node.Node",
    "بولتدب_نود_نود_احذف": "boltdb.node.Node.delete",
    "بولتدب_نود_نود_احذف_تشيلد": "boltdb.node.Node.remove_child",
    "بولتدب_نود_نود_اقرأ": "boltdb.node.Node.read",
    "بولتدب_نود_نود_اكتب": "boltdb.node.Node.write",
    "بولتدب_نود_نود_التالي_سيبلينج": "boltdb.node.Node.next_sibling",
    "بولتدب_نود_نود_بريف_سيبلينج": "boltdb.node.Node.prev_sibling",
    "بولتدب_نود_نود_بوت": "boltdb.node.Node.put",
    "بولتدب_نود_نود_تشيلد_عند": "boltdb.node.Node.child_at",
    "بولتدب_نود_نود_تشيلد_فهرس": "boltdb.node.Node.child_index",
    "بولتدب_نود_نود_حجم": "boltdb.node.Node.size",
    "بولتدب_نود_نود_روت": "boltdb.node.Node.root",
    "بولتدب_نود_نود_ريبالانك": "boltdb.node.Node.rebalance",
    "بولتدب_نود_نود_سبيل": "boltdb.node.Node.spill",
    "بولتدب_نود_نود_فري": "boltdb.node.Node.free",
    "بولتدب_نود_نود_قسّم": "boltdb.node.Node.split",
    "بولتدب_نود_نود_قسّم_تو": "boltdb.node.Node.split_two",
    "بولتدب_نود_نود_نوم_تشيلدرين": "boltdb.node.Node.num_children",
    "بولتدب_نود_ينود": "boltdb.node.Inode",
}

BOLTDB_CONSTS = {
    "بولتدب_دب_باجيسيز": "boltdb.db.PAGESIZE",
}

IMPORT_MODULES = ['boltdb', 'boltdb.bucket', 'boltdb.cursor', 'boltdb.db', 'boltdb.freelist', 'boltdb.node', 'boltdb.page', 'boltdb.rwlock', 'boltdb.tx']
IMPORT_CHECK = r"(?<![\w.])(?:boltdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOLTDB_HELP = [
    "# boltdb - مكتبة boltdb للغة APL",
]

_BOLTDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boltdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOLTDB_CONSTS:
        return BOLTDB_CONSTS[word]
    if word in BOLTDB_FUNCS:
        return BOLTDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOLTDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOLTDB_TOKEN.sub(_boltdb_replace, text)
