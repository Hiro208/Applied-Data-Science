import matplotlib.pyplot as plt

# 定义Hyperparameters
theta1 = 0.0  # 初始值 a)
theta2 = 0.0  # 初始值 a)
eta = 0.1  # 学习率 b)
iterations = 20  # 迭代次数 c)

# 记录数据绘图
theta1_history = [theta1]
theta2_history = [theta2]

# 批量梯度下降循环
print(f"{'Iteration':<10} | {'theta1':<10} | {'theta2':<10}")
print("-" * 35)

for i in range(1, iterations + 1):
    # 计算偏导数
    grad_theta1 = 2 * (theta1 - 1)
    grad_theta2 = 4 * (theta2 + 3)

    # 梯度下降公式
    theta1 = theta1 - eta * grad_theta1
    theta2 = theta2 - eta * grad_theta2

    # 记录历史
    theta1_history.append(theta1)
    theta2_history.append(theta2)

    if i <= 5 or i % 5 == 0:
        print(f"{i:<10} | {theta1:<10.4f} | {theta2:<10.4f}")

# 绘图
plt.figure(figsize=(10, 5))
plt.plot(range(iterations + 1), theta1_history, label='$\theta_1$ (Target: 1)', marker='o')
plt.plot(range(iterations + 1), theta2_history, label='$\theta_2$ (Target: -3)', marker='s')
plt.axhline(y=1, color='r', linestyle='--', alpha=0.3)
plt.axhline(y=-3, color='g', linestyle='--', alpha=0.3)
plt.xlabel('Iterations')
plt.ylabel('Theta Value')
plt.title('Theta Values Convergence over Iterations')
plt.legend()
plt.grid(True)
plt.show()
