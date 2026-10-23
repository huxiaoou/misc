import pandas as pd
from dataclasses import dataclass, field


@dataclass
class Sample:
    x: pd.DataFrame = field(default_factory=pd.DataFrame)
    y: pd.DataFrame = field(default_factory=pd.DataFrame)

    def __bool__(self):
        return not any([self.x.empty, self.y.empty])


if __name__ == "__main__":
    s0 = Sample()
    if s0:
        print("s0 is not empty")
    else:
        print("s0 is empty")

    s1 = Sample(y=pd.DataFrame({"a": [1, 2, 3]}))
    if bool(s1):
        print("s1 is not empty")
    else:
        print("s1 is empty")

    s2 = Sample(x=pd.DataFrame({"b": [4, 5, 6]}), y=pd.DataFrame({"a": [1, 2, 3]}))
    if s2:
        print("s2 is not empty")
    else:
        print("s2 is empty")
