同名加载测试初稿未执行。初稿 R09 以一个不同的模块对象表示位置替换，身份守卫会先拒绝不同对象，因此未单独触到路径守卫。正式测试只在同一测试进程内临时改这一个对象的 __file__ 属性，测试后恢复。给出改前和改后原文。其他检查和预期不变，不改生产适配或两个角色源码。

```diff
-        bad=types.ModuleType('live_q2')
-        bad.__file__=str(peer/'live_q2.py')
-        rejects('R09',lambda:route.bind(**dict(kw,graph=dict(graph,live_q2=bad))))
+        saved=h.__file__
+        h.__file__=str(peer/'live_q2.py')
+        try:
+            rejects('R09',lambda:route.bind(**kw))
+        finally:
+            h.__file__=saved
```
