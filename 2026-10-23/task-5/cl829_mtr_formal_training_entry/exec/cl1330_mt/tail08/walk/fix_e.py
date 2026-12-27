from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'site/posix_on_pc.py';s=p.read_text(encoding='utf-8')
a="    def stat(self,follow_symlinks=True):return os.stat(self.path,follow_symlinks=follow_symlinks)\n"
assert s.count(a)==1
p.write_bytes(s.replace(a,a+"""    def is_dir(self,follow_symlinks=True):return stat.S_ISDIR(self.stat(follow_symlinks=follow_symlinks).st_mode)
    def is_file(self,follow_symlinks=True):return stat.S_ISREG(self.stat(follow_symlinks=follow_symlinks).st_mode)
    def is_symlink(self):return stat.S_ISLNK(os.lstat(self.path).st_mode)
    def is_junction(self):return False
""").encode());print('ok')
