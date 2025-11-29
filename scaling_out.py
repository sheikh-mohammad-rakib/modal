import modal

image = modal.Image.debian_slim().pip_install("numpy")

app = modal.App("example-scaling-out", image=image)


@app.function()
def square(x=2):
    import numpy as np

    print(f"The square of {x} is {np.square(x)}")


# 1) Create a local entrypoint function
@app.local_entrypoint()
def main():
    # 2) Run `.map` to process inputs in parallel (wrap with list command to execute)
    list(square.map(range(100)))
