# Deep Learning, Spring 2027

Code for the course: one folder per week, each with that week's notebook.

## Setup

Python 3.10 or newer. On macOS and Linux the command is `python3`; on Windows it is `py`.

macOS and Linux:

```bash
python3 setup_environment.py   # makes .venv/ with PyTorch for your machine (CUDA, Apple MPS or CPU)
python3 fetch_datasets.py      # downloads the datasets into datasets/ (or: --week 5)
.venv/bin/jupyter lab          # opens JupyterLab in your browser
```

Windows (PowerShell or Command Prompt):

```bat
py setup_environment.py
py fetch_datasets.py
.venv\Scripts\jupyter lab
```

Then open a week's notebook and choose the kernel **Python (Spring 2027 Deep Learning)** (in JupyterLab: Kernel, Change Kernel; in VS Code: Select Kernel at the top right).

Datasets are not stored in this repository: `fetch_datasets.py` downloads them from their original sources (listed in `datasets.json`) and checks them. Notebooks read them from `../datasets/`.

New to Python? Start with [Intro-to-Python](Intro-to-Python/).

## Schedule

| Week | Date | Topic | Code |
|---|---|---|---|
| 1 | Mon Jan 11 | Artificial Neurons and Loss Functions | [Week-01-Neurons-and-Gradient-Descent](Week-01-Neurons-and-Gradient-Descent/Week-1.ipynb) |
|  | Wed Jan 13 | Gradient Descent |  |
| 2 | Mon Jan 18 | Martin Luther King Jr. Day | [Week-02-Linear-Regression-to-Classification](Week-02-Linear-Regression-to-Classification/Week-2.ipynb) |
|  | Wed Jan 20 | From Linear Regression to Classification |  |
| 3 | Mon Jan 25 | Cross-Entropy and Softmax | [Week-03-Cross-Entropy-and-MLPs](Week-03-Cross-Entropy-and-MLPs/Week-3.ipynb) |
|  | Wed Jan 27 | Multilayer Perceptrons (MLPs) |  |
| 4 | Mon Feb 01 | Backpropagation | [Week-04-Backpropagation](Week-04-Backpropagation/Week-4.ipynb) |
|  | Wed Feb 03 | Implementing Backpropagation |  |
| 5 | Mon Feb 08 | Advanced Optimizers | [Week-05-Optimizers-and-Regularization](Week-05-Optimizers-and-Regularization/Week-5.ipynb) |
|  | Wed Feb 10 | Weight Initialization and Regularization |  |
| 6 | Mon Feb 15 | Deep Learning with PyTorch | [Week-06-PyTorch-and-PINNs](Week-06-PyTorch-and-PINNs/Week-6.ipynb) |
|  | Wed Feb 17 | Physics-Informed Neural Networks (PINNs) |  |
| 7 | Mon Feb 22 | Reinforcement Learning (RL) and Policy Gradients | [Week-07-Policy-Gradients-and-CNNs](Week-07-Policy-Gradients-and-CNNs/Week-7.ipynb) |
|  | Wed Feb 24 | Convolutional Neural Networks (CNNs) |  |
| 8 | Mon Mar 01 | Deep CNNs | [Week-08-Deep-CNNs-and-ResNet](Week-08-Deep-CNNs-and-ResNet/Week-8.ipynb) |
|  | Wed Mar 03 | Inception and ResNet |  |
| 9 | Mon Mar 08 | Transfer Learning | [Week-09-Transfer-Learning-and-Detection](Week-09-Transfer-Learning-and-Detection/Week-9.ipynb) |
|  | Wed Mar 10 | Object Detection |  |
| 10 | Mon Mar 15 | Project 1 presentations, day 1 |  |
|  | Wed Mar 17 | Project 1 presentations, day 2 |  |
| 11 | Mon Mar 22 | Spring break |  |
|  | Wed Mar 24 | Spring break |  |
| 12 | Mon Mar 29 | You Only Look Once (YOLO) | [Week-12-YOLO-and-Segmentation](Week-12-YOLO-and-Segmentation/Week-12.ipynb) |
|  | Wed Mar 31 | Image Segmentation |  |
| 13 | Mon Apr 05 | Exam | [Week-13-RNNs-and-LSTMs](Week-13-RNNs-and-LSTMs/Week-13.ipynb) |
|  | Wed Apr 07 | Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM) |  |
| 14 | Mon Apr 12 | Attention | [Week-14-Attention-and-Transformers](Week-14-Attention-and-Transformers/Week-14.ipynb) |
|  | Wed Apr 14 | The Transformer |  |
| 15 | Mon Apr 19 | Pretraining Language Models | [Week-15-Pretraining-and-LoRA](Week-15-Pretraining-and-LoRA/Week-15.ipynb) |
|  | Wed Apr 21 | Low-Rank Adaptation (LoRA) |  |
| 16 | Mon Apr 26 | Reinforcement Learning from Human Feedback (RLHF) | [Week-16-RLHF-and-Vision-Transformers](Week-16-RLHF-and-Vision-Transformers/Week-16.ipynb) |
|  | Wed Apr 28 | Vision Transformers (ViTs) |  |

## Datasets

| Dataset | Weeks | Source | License |
|---|---|---|---|
| us-state-data | 2 | [link](https://raw.githubusercontent.com/rtwhite1546/Summer-2026-Deep-Learning/main/data/US_State_Data.csv) | Ryan's own course file |
| mnist-npz | 4, 5 | [link](https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz) | CC BY-SA 3.0 (MNIST, LeCun et al.), Keras mirror |
| mnist | 7 | library | CC BY-SA 3.0 (MNIST, LeCun et al.) |
| imdb | 13, 14, 15 | [link](https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz) | Large Movie Review Dataset (Maas et al. 2011), research use |
| imagenette2-160 | 16 | [link](https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-160.tgz) | Apache-2.0 (fast.ai Imagenette); images from ImageNet |
| imagenette2 | 6, 7, 8, 9 | [link](https://s3.amazonaws.com/fast-ai-imageclas/imagenette2.tgz) | Apache-2.0 (fast.ai Imagenette); images from ImageNet |
| pascal-voc-2007 | 9, 12 | library | PASCAL VOC 2007 (Everingham et al.); Flickr images, research use |
