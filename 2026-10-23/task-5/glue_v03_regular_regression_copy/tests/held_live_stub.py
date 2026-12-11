"""Local test double for historical process/file evidence; never used in production."""
class ExactHeldExceptionValidator:
    @classmethod
    def approved_d_v0_12(cls,**kwargs):return cls()
    def validate(self,**kwargs):return {'other_unsettled_count':0,'proof':'SYNTHETIC_LOCAL_ONLY'}
