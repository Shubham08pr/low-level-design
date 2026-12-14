from builders.computer_builder import ComputerBuilder


class GamingComputerDirector:

    def __init__(self, builder: ComputerBuilder):
        self.builder = builder

    def build_computer(self):
        return (
            self.builder
            .set_cpu("Intel i9")
            .set_ram(32)
            .set_storage("1TB SSD")
            .set_gpu("NVIDIA RTX")
            .build()
        )