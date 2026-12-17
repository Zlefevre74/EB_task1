from dataclasses import dataclass, field

@dataclass
class RetryBudget:

    max_tokens: float = 10.0
    token_ratio: float = 0.1
    tokens: float = field(init=False)

    def __post_init__(self) -> None:
        self.tokens = self.max_tokens

    @property
    def can_retry(self) -> bool:
        return self.tokens > self.max_tokens / 2

    def record_success(self) -> None:
        self.tokens = min(self.tokens + self.token_ratio, self.max_tokens)

    def record_failure(self) -> None:
        self.tokens = max(0.0, self.tokens - 1.00)