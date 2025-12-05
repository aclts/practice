import torch
import torch.nn as nn


class MLPForMNIST(nn.Module):
    def __init__(self, hidden_sizes=(256,128),num_classes=10):
        #call parent class constructor, which is NN.module, then add child parameters i.e. hidden_sizes, num_classes
        super().__init__()
        layers = []
        input_dim = 28*28
        dims = (input_dim, *hidden_sizes) #[784, 256, 128]
        #zip iterates over pairs of dimensions from dims
        for in_dim, out_dim in zip(dims[:-1], dims[1:]):
            layers.append(nn.Linear(in_dim, out_dim))
            layers.append(nn.ReLU())
        layers.append(nn.Linear(dims[-1], num_classes))
        self.net = nn.Sequential(*layers)
# for dim in dims:


    def forward(self, x):
        x = torch.flatten(x, start_dim=1)
        output = self.net(x)
        return output
    
if __name__ == "__main__":
    test_input = torch.randn(5,1,28,28)
    network = MLPForMNIST()
    output_logits = network.forward(test_input)
    print(test_input.shape)
    print("output shape:", output_logits.shape)


# hidden_sizes=(256,128)
# input_dim = 28*28
# dims = (input_dim, *hidden_sizes) #[784, 256, 128]
# #zip iterates over pairs of dimensions from dims
# for in_dim, out_dim in zip(dims[:-1], dims[1:]):
#     print(in_dim,out_dim)
# linear_layer = nn.Linear(in_features=2, out_features=2)
# input_tensor = torch.randn(2, 2)

# # Pass the input through the linear layer
# print(linear_layer.weight)
# print(linear_layer.bias)
# output_tensor = linear_layer(input_tensor)

# # The output tensor will have a shape of (64, 20)
# print(output_tensor.size())
# print(input_tensor)
# print(output_tensor)