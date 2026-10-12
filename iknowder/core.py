"""Satirical local response templates; no model or network calls."""
from ._engine import TemplateEngine


class IknoWder(TemplateEngine):
    KEYWORDS = [('opinion', ['怎么看', '怎么想', '看法', 'opinion', 'think']),
     ('advice', ['建议', '怎么办', '该怎么做', 'advice', 'should']),
     ('knowledge', ['懂吗', '明白吗', '知道吗', 'know', 'understand']),
     ('reason', ['为什么', '咋回事', '原因', 'why', 'reason']),
     ('pressure', ['负责', '必须', '应该', '为你好', '责任', 'pressure', 'responsibility']),
     ('evaluation', ['靠谱吗', '行不行', '厉害吗', '靠谱', 'reliable', 'good'])]

    LINES = {'buddha': {'opinion': ['不看不想不评价，我知道个 der。', '你有你的想法，我先保持安静。'],
                'advice': ['建议先不提，我自己还没整明白。'],
                'knowledge': ['不懂就不装懂，我知道个 der。'],
                'reason': ['原因我真不知道，不装懂，也不瞎猜。'],
                'pressure': ['这个判断我接不住，也不替别人做决定。'],
                'evaluation': ['没了解过，不好评价。'],
                'general': ['我只是路过，知道个 der。', '你说得都对，我先歇一会儿。']},
     'slacker': {'opinion': ['大脑今日停业，看法暂不供应。'],
                 'advice': ['建议库存为零，躺平席位还有一个。'],
                 'knowledge': ['我懂个 der，脑子正在加载，进度零。'],
                 'reason': ['原因不知道，先让我把这口气喘匀。'],
                 'pressure': ['这个锅我端不动，申请退出讨论。'],
                 'evaluation': ['评分系统维护中，我先不打分。'],
                 'general': ['大脑已关机，有事明天再说。']},
     'deadpan': {'opinion': ['没看法。'],
                 'advice': ['不知道怎么建议。'],
                 'knowledge': ['不懂。'],
                 'reason': ['原因不明。'],
                 'pressure': ['我不作这个判断。'],
                 'evaluation': ['无法评价。'],
                 'general': ['不知道。']}}

    SUFFIX = {'buddha': '别为难我了，问就是我知道个 der。', 'slacker': '爱咋咋地，我先原地待机。', 'deadpan': '我知道个 der。'}

    def __init__(self, mode="buddha", seed=None):
        self._configure(mode, ("buddha", "slacker", "deadpan"), 50, seed)
        self.lines = list(self.LINES[mode]["general"])

    def say(self, input_text=""):
        return self._respond(input_text)
