Last updated: 2026-12-07

# مكتبة boltdb للغة APL

مكتبة boltdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `boltdb`.

## التثبيت

```
عمار مكتبة تحميل boltdb
```

أو من داخل مشروعك:

```apl
استورد boltdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `boltdb`، فلازم تكون متسطبة:

```
pip install boltdb
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 91، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولتدب_باج_باج` | `boltdb.page.Page` | دالة |
| `بولتدب_باج_باج_اكتب_هيدير` | `boltdb.page.Page.write_header` | دالة |
| `بولتدب_باج_باج_اكتب_يدس` | `boltdb.page.Page.write_ids` | دالة |
| `بولتدب_باج_باج_اكتب_ينوديس` | `boltdb.page.Page.write_inodes` | دالة |
| `بولتدب_باج_باج_برانتش_يليمس` | `boltdb.page.Page.branch_elems` | دالة |
| `بولتدب_باج_باج_فروم_بيانات` | `boltdb.page.page_from_data` | دالة |
| `بولتدب_باج_باج_فري_يدس` | `boltdb.page.Page.free_ids` | دالة |
| `بولتدب_باج_باج_ليف_يليمس` | `boltdb.page.Page.leaf_elems` | دالة |
| `بولتدب_باج_باج_هل_ليف` | `boltdb.page.Page.is_leaf` | دالة |
| `بولتدب_بوكيت_بوكيت` | `boltdb.bucket.Bucket` | دالة |
| `بولتدب_بوكيت_بوكيت_إنشاء_بوكيت` | `boltdb.bucket.Bucket.create_bucket` | دالة |
| `بولتدب_بوكيت_بوكيت_احذف` | `boltdb.bucket.Bucket.delete` | دالة |
| `بولتدب_بوكيت_بوكيت_احذف_بوكيت` | `boltdb.bucket.Bucket.delete_bucket` | دالة |
| `بولتدب_بوكيت_بوكيت_باج_نود` | `boltdb.bucket.Bucket.page_node` | دالة |
| `بولتدب_بوكيت_بوكيت_بوت` | `boltdb.bucket.Bucket.put` | دالة |
| `بولتدب_بوكيت_بوكيت_بوكيت` | `boltdb.bucket.Bucket.bucket` | دالة |
| `بولتدب_بوكيت_بوكيت_جلب` | `boltdb.bucket.Bucket.get` | دالة |
| `بولتدب_بوكيت_بوكيت_ريبالانك` | `boltdb.bucket.Bucket.rebalance` | دالة |
| `بولتدب_بوكيت_بوكيت_سبيل` | `boltdb.bucket.Bucket.spill` | دالة |
| `بولتدب_بوكيت_بوكيت_كورسور` | `boltdb.bucket.Bucket.cursor` | دالة |
| `بولتدب_بوكيت_بوكيت_نود` | `boltdb.bucket.Bucket.node` | دالة |
| `بولتدب_بوكيت_بوكيت_ينلين_قيمة` | `boltdb.bucket.Bucket.inline_value` | دالة |
| `بولتدب_بوكيت_بوكيت_ينلينيبل` | `boltdb.bucket.Bucket.inlineable` | دالة |
| `بولتدب_تكس_تكس` | `boltdb.tx.Tx` | دالة |
| `بولتدب_تكس_تكس_أغلق` | `boltdb.tx.Tx.close` | دالة |
| `بولتدب_تكس_تكس_إنشاء_بوكيت` | `boltdb.tx.Tx.create_bucket` | دالة |
| `بولتدب_تكس_تكس_احذف_بوكيت` | `boltdb.tx.Tx.delete_bucket` | دالة |
| `بولتدب_تكس_تكس_اكتب` | `boltdb.tx.Tx.write` | دالة |
| `بولتدب_تكس_تكس_اكتب_ميتا` | `boltdb.tx.Tx.write_meta` | دالة |
| `بولتدب_تكس_تكس_الوكات` | `boltdb.tx.Tx.allocate` | دالة |
| `بولتدب_تكس_تكس_باج` | `boltdb.tx.Tx.page` | دالة |
| `بولتدب_تكس_تكس_بوكيت` | `boltdb.tx.Tx.bucket` | دالة |
| `بولتدب_تكس_تكس_حجم` | `boltdb.tx.Tx.size` | دالة |
| `بولتدب_تكس_تكس_كورسور` | `boltdb.tx.Tx.cursor` | دالة |
| `بولتدب_تكس_تكس_كوميت` | `boltdb.tx.Tx.commit` | دالة |
| `بولتدب_تكس_تكس_كوميت_فريليست` | `boltdb.tx.Tx.commit_freelist` | دالة |
| `بولتدب_تكس_تكس_يد` | `boltdb.tx.Tx.id` | دالة |
| `بولتدب_دب_بولت_DB` | `boltdb.db.BoltDB` | دالة |
| `بولتدب_دب_بولت_DB_أغلق` | `boltdb.db.BoltDB.close` | دالة |
| `بولتدب_دب_بولت_DB_الوكات` | `boltdb.db.BoltDB.allocate` | دالة |
| `بولتدب_دب_بولت_DB_باج` | `boltdb.db.BoltDB.page` | دالة |
| `بولتدب_دب_بولت_DB_بداية` | `boltdb.db.BoltDB.begin` | دالة |
| `بولتدب_دب_بولت_DB_حدّث` | `boltdb.db.BoltDB.update` | دالة |
| `بولتدب_دب_بولت_DB_عرض` | `boltdb.db.BoltDB.view` | دالة |
| `بولتدب_دب_بولت_DB_ميتا` | `boltdb.db.BoltDB.meta` | دالة |
| `بولتدب_رولوك_RW_قفل` | `boltdb.rwlock.RWLock` | دالة |
| `بولتدب_رولوك_RW_قفل_ر_اكوير` | `boltdb.rwlock.RWLock.r_acquire` | دالة |
| `بولتدب_رولوك_RW_قفل_ر_ريليس` | `boltdb.rwlock.RWLock.r_release` | دالة |
| `بولتدب_رولوك_RW_قفل_و_اكوير` | `boltdb.rwlock.RWLock.w_acquire` | دالة |
| `بولتدب_رولوك_RW_قفل_و_ريليس` | `boltdb.rwlock.RWLock.w_release` | دالة |
| `بولتدب_فريليست_فري_قائمة` | `boltdb.freelist.FreeList` | دالة |
| `بولتدب_فريليست_فري_قائمة_اقرأ` | `boltdb.freelist.FreeList.read` | دالة |
| `بولتدب_فريليست_فري_قائمة_اكتب` | `boltdb.freelist.FreeList.write` | دالة |
| `بولتدب_فريليست_فري_قائمة_الوكات` | `boltdb.freelist.FreeList.allocate` | دالة |
| `بولتدب_فريليست_فري_قائمة_الوكات_جديد` | `boltdb.freelist.FreeList.allocate_new` | دالة |
| `بولتدب_فريليست_فري_قائمة_بيندينج_عدد` | `boltdb.freelist.FreeList.pending_count` | دالة |
| `بولتدب_فريليست_فري_قائمة_حجم` | `boltdb.freelist.FreeList.size` | دالة |
| `بولتدب_فريليست_فري_قائمة_رولباك` | `boltdb.freelist.FreeList.rollback` | دالة |
| `بولتدب_فريليست_فري_قائمة_عدد` | `boltdb.freelist.FreeList.count` | دالة |
| `بولتدب_فريليست_فري_قائمة_فري` | `boltdb.freelist.FreeList.free` | دالة |
| `بولتدب_فريليست_فري_قائمة_فري_عدد` | `boltdb.freelist.FreeList.free_count` | دالة |
| `بولتدب_كورسور_كورسور` | `boltdb.cursor.Cursor` | دالة |
| `بولتدب_كورسور_كورسور_آخر` | `boltdb.cursor.Cursor.last` | دالة |
| `بولتدب_كورسور_كورسور_أول` | `boltdb.cursor.Cursor.first` | دالة |
| `بولتدب_كورسور_كورسور_ابحث` | `boltdb.cursor.Cursor.seek` | دالة |
| `بولتدب_كورسور_كورسور_التالي` | `boltdb.cursor.Cursor.next` | دالة |
| `بولتدب_كورسور_كورسور_بريف` | `boltdb.cursor.Cursor.prev` | دالة |
| `بولتدب_كورسور_كورسور_مفتاح_قيمة` | `boltdb.cursor.Cursor.key_value` | دالة |
| `بولتدب_كورسور_كورسور_نود` | `boltdb.cursor.Cursor.node` | دالة |
| `بولتدب_كورسور_يليم_ريف` | `boltdb.cursor.ElemRef` | دالة |
| `بولتدب_كورسور_يليم_ريف_عدد` | `boltdb.cursor.ElemRef.count` | دالة |
| `بولتدب_كورسور_يليم_ريف_هل_ليف` | `boltdb.cursor.ElemRef.is_leaf` | دالة |
| `بولتدب_نود_نود` | `boltdb.node.Node` | دالة |
| `بولتدب_نود_نود_احذف` | `boltdb.node.Node.delete` | دالة |
| `بولتدب_نود_نود_احذف_تشيلد` | `boltdb.node.Node.remove_child` | دالة |
| `بولتدب_نود_نود_اقرأ` | `boltdb.node.Node.read` | دالة |
| `بولتدب_نود_نود_اكتب` | `boltdb.node.Node.write` | دالة |
| `بولتدب_نود_نود_التالي_سيبلينج` | `boltdb.node.Node.next_sibling` | دالة |
| `بولتدب_نود_نود_بريف_سيبلينج` | `boltdb.node.Node.prev_sibling` | دالة |
| `بولتدب_نود_نود_بوت` | `boltdb.node.Node.put` | دالة |
| `بولتدب_نود_نود_تشيلد_عند` | `boltdb.node.Node.child_at` | دالة |
| `بولتدب_نود_نود_تشيلد_فهرس` | `boltdb.node.Node.child_index` | دالة |
| `بولتدب_نود_نود_حجم` | `boltdb.node.Node.size` | دالة |
| `بولتدب_نود_نود_روت` | `boltdb.node.Node.root` | دالة |
| `بولتدب_نود_نود_ريبالانك` | `boltdb.node.Node.rebalance` | دالة |
| `بولتدب_نود_نود_سبيل` | `boltdb.node.Node.spill` | دالة |
| `بولتدب_نود_نود_فري` | `boltdb.node.Node.free` | دالة |
| `بولتدب_نود_نود_قسّم` | `boltdb.node.Node.split` | دالة |
| `بولتدب_نود_نود_قسّم_تو` | `boltdb.node.Node.split_two` | دالة |
| `بولتدب_نود_نود_نوم_تشيلدرين` | `boltdb.node.Node.num_children` | دالة |
| `بولتدب_نود_ينود` | `boltdb.node.Inode` | دالة |
| `بولتدب_دب_باجيسيز` | `boltdb.db.PAGESIZE` | ثابت |
