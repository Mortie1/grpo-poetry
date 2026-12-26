from dataclasses import dataclass
from typing import Callable

from datasets import Dataset
from peft import PeftConfig
from trl import GRPOTrainer, GRPOConfig


@dataclass
class ModelConfig:
    model: str = "Qwen/Qwen2.5-0.5B-Instruct"
    peft_config: PeftConfig = PeftConfig()

x = GRPOConfig()

def build_trainer(
    model: ModelConfig, grpo_config: GRPOConfig, train_dataset: Dataset, reward_funcs: list[Callable]
) -> GRPOTrainer:
    return GRPOTrainer(
        model=model.model,
        reward_funcs=reward_funcs,
        args=grpo_config,
        train_dataset=train_dataset
    )
