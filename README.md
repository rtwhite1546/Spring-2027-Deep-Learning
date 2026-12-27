# Deep Learning, Spring 2027

Code for the course: one folder per week, each with that week's notebook.

## Setup

```bash
python setup_environment.py   # makes .venv/ with PyTorch for your machine (CUDA, Apple MPS or CPU)
python fetch_datasets.py      # downloads the datasets into datasets/ (or: --week 5)
```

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

## To do

Code this term's plan needs that is not written yet (each is a TODO cell in its notebook):

- [Week 1](Week-01-Neurons-and-Gradient-Descent/Week-1.ipynb), Lecture 1 (Artificial Neurons and Loss Functions): Predict with ŷ = Xw and compute the squared error for weights chosen by hand, then try to improve them. The least-squares cell below solves for w at once with the normal equation; this term w is found by gradient descent (Lectures 2 and 3).
- [Week 1](Week-01-Neurons-and-Gradient-Descent/Week-1.ipynb), Lecture 2 (Gradient Descent): Gradient descent on ŷ = wx, one weight, with the squared error.
- [Week 1](Week-01-Neurons-and-Gradient-Descent/Week-1.ipynb), Lecture 2 (Gradient Descent): What goes wrong: a learning rate that is too large, and a loss with two minima.
- [Week 1](Week-01-Neurons-and-Gradient-Descent/Week-1.ipynb), Lecture 2 (Gradient Descent): Gradient descent in 2D, with the path drawn on the contour lines.
- [Week 2](Week-02-Linear-Regression-to-Classification/Week-2.ipynb), Lecture 3 (From Linear Regression to Classification): Put a sigmoid on the linear model and train it with the squared error: the first classifier. Cross-entropy comes in Lecture 4, so the logistic classifier with cross-entropy is in Week 3.
- [Week 3](Week-03-Cross-Entropy-and-MLPs/Week-3.ipynb), Lecture 4 (Cross-Entropy and Softmax): Moved here from the classification lecture: compare squared error and cross-entropy on one sigmoid neuron that starts out very wrong (why least squares stalls).
- [Week 3](Week-03-Cross-Entropy-and-MLPs/Week-3.ipynb), Lecture 4 (Cross-Entropy and Softmax): One-hot labels and softmax, then MNIST with softmax and no hidden layer.
- [Week 3](Week-03-Cross-Entropy-and-MLPs/Week-3.ipynb), Lecture 5 (Multilayer Perceptrons (MLPs)): XOR: show that one neuron cannot separate it, then a hidden layer with weights set by hand that can.
- [Week 4](Week-04-Backpropagation/Week-4.ipynb), Lecture 6 (Backpropagation): The gradient of one sigmoid neuron, step by step along its graph.
- [Week 4](Week-04-Backpropagation/Week-4.ipynb), Lecture 6 (Backpropagation): A tiny net's gradient from backpropagation, checked against small nudges of each weight.
- [Week 4](Week-04-Backpropagation/Week-4.ipynb), Lecture 7 (Implementing Backpropagation): A skeleton of the class to fill in together: forward, gradients, update. The finished class is below.
- [Week 5](Week-05-Optimizers-and-Regularization/Week-5.ipynb), Lecture 8 (Advanced Optimizers): Add momentum and Adam to the NumPy class. The update rules are below; the Fall 2026 code has them only in PyTorch (Week 6).
- [Week 6](Week-06-PyTorch-and-PINNs/Week-6.ipynb), Lecture 10 (Deep Learning with PyTorch): Turn this into a workshop: choose the cells students write themselves (the Fall 2026 notebook is a finished demo).
- [Week 6](Week-06-PyTorch-and-PINNs/Week-6.ipynb), Lecture 11 (Physics-Informed Neural Networks (PINNs)): New lecture, no earlier code: a small PINN with autograd. Take derivatives of the network with respect to its input, put the differential equation in the loss, and keep the example small (second derivatives can be fussy to train).
- [Week 7](Week-07-Policy-Gradients-and-CNNs/Week-7.ipynb), Lecture 12 (Reinforcement Learning (RL) and Policy Gradients): New lecture, no earlier code: a policy gradient on a small game. The policy is a small network, the gradient is weighted by the reward, and a baseline is subtracted. The policy update in Week 16 (RLHF) uses the same gradient and can be a starting point.
- [Week 7](Week-07-Policy-Gradients-and-CNNs/Week-7.ipynb), Lecture 13 (Convolutional Neural Networks (CNNs)): Slide one kernel over an image by hand, before `nn.Conv2d`.
- [Week 7](Week-07-Policy-Gradients-and-CNNs/Week-7.ipynb), Lecture 13 (Convolutional Neural Networks (CNNs)): Backpropagation through a convolution, checked against autograd.
- [Week 8](Week-08-Deep-CNNs-and-ResNet/Week-8.ipynb), Lecture 15 (Inception and ResNet): Decide what to keep: the plan has one Inception block and one residual block. The five later families (DenseNet, ResNeXt, EfficientNet, ConvNeXt, Inception-v3) and the experiment that trains all eight networks for several hours go beyond it.
- [Week 9](Week-09-Transfer-Learning-and-Detection/Week-9.ipynb), Lecture 17 (Object Detection): Write IoU and non-maximum suppression by hand: the cells below use the torchvision functions `box_iou` and `nms`.
- [Week 9](Week-09-Transfer-Learning-and-Detection/Week-9.ipynb), Lecture 17 (Object Detection): Decide what to keep: R-CNN, Fast R-CNN and Faster R-CNN (from "Build R-CNN regions" on) go beyond the plan's boxes, sliding windows, IoU and NMS.
- [Week 12](Week-12-YOLO-and-Segmentation/Week-12.ipynb), Lecture 18 (You Only Look Once (YOLO)): Open with a short recap of IoU and NMS (almost three weeks after Lecture 17).
- [Week 12](Week-12-YOLO-and-Segmentation/Week-12.ipynb), Lecture 19 (Image Segmentation): No earlier code (the Fall 2026 notebook was a placeholder): transpose convolution on a small array, then a small U-Net.
- [Week 13](Week-13-RNNs-and-LSTMs/Week-13.ipynb), Lecture 20 (Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM)): One step of an RNN and of an LSTM cell from the formulas, with backpropagation through the LSTM cell.
- [Week 13](Week-13-RNNs-and-LSTMs/Week-13.ipynb), Lecture 20 (Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM)): GRUs are dropped this term: replace the GRU in the small order task and remove it from the model comparison.
- [Week 14](Week-14-Attention-and-Transformers/Week-14.ipynb), Lecture 21 (Attention): A small neural language model: embed the last few words, predict the next one.
- [Week 14](Week-14-Attention-and-Transformers/Week-14.ipynb), Lecture 22 (The Transformer): Multi-head attention, positional encodings and the full transformer block written out in PyTorch: the classifier below uses the ready-made `nn.TransformerEncoderLayer`.
- [Week 15](Week-15-Pretraining-and-LoRA/Week-15.ipynb), Lecture 23 (Pretraining Language Models): Sample from a small pretrained GPT: greedy, temperature, top-k and top-p, and beam search.
- [Week 15](Week-15-Pretraining-and-LoRA/Week-15.ipynb), Lecture 24 (Low-Rank Adaptation (LoRA)): New lecture, no earlier code: add the product AB to one linear layer with W fixed, then fine-tune a small pretrained GPT that way and compare the number of trained weights.
- [Week 16](Week-16-RLHF-and-Vision-Transformers/Week-16.ipynb), Lecture 25 (Reinforcement Learning from Human Feedback (RLHF)): PPO's clipped step: the policy update below is a plain policy gradient with a KL penalty.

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
