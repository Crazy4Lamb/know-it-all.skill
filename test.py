import json
import subprocess
import sys
import unittest
from iknowder import IknoWder


class BehaviorTests(unittest.TestCase):
    def test_categories(self):
        bot = IknoWder()
        for category, keywords in bot.KEYWORDS:
            for keyword in keywords:
                self.assertEqual(bot.classify(keyword), category)
        self.assertEqual(bot.classify("完全未知话题 XYZ"), "general")

    def test_modes_and_seed(self):
        outputs = []
        for mode in ['buddha', 'slacker', 'deadpan']:
            kw = {"style": mode} if 'iknowder.skill' == "diewei.skill" else {"mode": mode}
            first, second = IknoWder(seed=7, **kw), IknoWder(seed=7, **kw)
            texts = ["怎么看", "完全未知话题"] * 4
            self.assertEqual(first.batch(texts), second.batch(texts))
            outputs.append(IknoWder(seed=7, **kw).say("怎么看"))
        self.assertEqual(len(set(outputs)), len(outputs))

    def test_input_and_configuration_errors(self):
        bot = IknoWder()
        for value in (None, 123, []):
            with self.assertRaises(TypeError):
                bot.say(value)
        self.assertTrue(bot.say("   "))
        with self.assertRaises(TypeError):
            bot.batch("not a list")
        kw = {"style": "unknown"} if 'iknowder.skill' == "diewei.skill" else {"mode": "unknown"}
        with self.assertRaises(ValueError):
            IknoWder(**kw)

    def test_cli_json(self):
        result = subprocess.run([sys.executable, "-m", "iknowder", "怎么看", "--seed", "7", "--json"], capture_output=True, text=True, encoding="utf-8", check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["category"], 'opinion')
        self.assertTrue(data["reply"])
        self.assertEqual(data["engine"], "local-templates")


if __name__ == "__main__":
    unittest.main()
