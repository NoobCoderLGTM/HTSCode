from dataclasses import dataclass


@dataclass
class HTCCodeResponseEntity:
    code: str
    desc: str


    def to_json(self):
        return {
            "code": self.code,
            "desc": self.desc
        }