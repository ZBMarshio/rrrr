# ROS-02 官方教程双语对照（ROS 2 Jazzy）

六篇官方教程按块对照：英文原文 → 中文译文 → 代码说明。`[n]` 是块号，**每篇从 1 重新开始**，与同目录 `ROS-02_英文骨架.md` 一一对应。

读法：先读英文自己理解，卡住再看紧跟的译文；译文按句直译，不替你把意思概括掉。

- `> **说明：**` 是代码块的一句话解释，不是原文。
- `> 〔原文此处有……〕` 是编者注：原文这里还有别的标签页（XML / YAML / CMake、macOS / Windows）或图片，本材料只保留 Python + Linux 版。
- 章节标题保留英文，方便回原文网站定位。

## 1. Creating a workspace

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-A-Workspace/Creating-A-Workspace.html

[1] **Goal:** Create a workspace and learn how to set up an overlay for development and testing.

> [1] **目标：** 创建一个工作空间，并学习如何为开发和测试设置覆盖层。

[2] **Tutorial level:** Beginner

> [2] **教程难度：** 初级

[3] **Time:** 20 minutes

> [3] **耗时：** 20 分钟

### 1.1 Background

[4] A workspace is a directory containing ROS 2 packages. Before using ROS 2, it's necessary to source your ROS 2 installation workspace in the terminal you plan to work in. This makes ROS 2's packages available for you to use in that terminal.

> [4] 工作空间是一个包含 ROS 2 包的目录。在使用 ROS 2 之前，有必要在你计划工作的终端中加载你的 ROS 2 安装工作空间的环境。这会使 ROS 2 的包在该终端中可供你使用。

[5] You also have the option of sourcing an "overlay" - a secondary workspace where you can add new packages without interfering with the existing ROS 2 workspace that you're extending, or "underlay". Your underlay must contain the dependencies of all the packages in your overlay. Packages in your overlay will override packages in the underlay.

> [5] 你还可以选择加载一个“覆盖层”环境——这是一个二级工作空间，你可以在其中添加新包，而不会干扰你正在扩展的现有 ROS 2 工作空间（即“底层环境”）。你的底层环境必须包含覆盖层中所有包的依赖。覆盖层中的包将覆盖底层环境中的包。

[6] It's also possible to have several layers of underlays and overlays, with each successive overlay using the packages of its parent underlays.

> [6] 也可以拥有多层底层环境和覆盖层，每一层后续的覆盖层都会使用其父级底层环境中的包。

### 1.2 Prerequisites

[7] * ROS 2 installation

[8] * colcon installation

[9] * git installation（https://git-scm.com/book/en/v2/Getting-Started-Installing-Git）

[10] * turtlesim installation

[11] * Have rosdep installed

[12] * SFU guide for Linux/Unix（https://www2.cs.sfu.ca/~ggbaker/reference/unix/）

[13] * Ubuntu Linux command-line guide for beginners（https://ubuntu.com/desktop/docs/en/latest/tutorial/the-linux-command-line-for-beginners/）

[14] * Understanding of basic terminal commands

[15] * Text editor of your choice

> [7] * 安装 ROS 2
>
> [8] * 安装 colcon
>
> [9] * 安装 git（https://git-scm.com/book/en/v2/Getting-Started-Installing-Git）
>
> [10] * 安装 turtlesim
>
> [11] * 已安装 rosdep
>
> [12] * SFU 的 Linux/Unix 指南（https://www2.cs.sfu.ca/~ggbaker/reference/unix/）
>
> [13] * Ubuntu Linux 初学者命令行指南（https://ubuntu.com/desktop/docs/en/latest/tutorial/the-linux-command-line-for-beginners/）
>
> [14] * 了解基本的终端命令
>
> [15] * 你选择的文本编辑器

### 1.3 Tasks

#### 1.3.1 Source ROS 2 environment

[16] Your main ROS 2 installation will be your underlay for this tutorial. (Keep in mind that an underlay does not necessarily have to be the main ROS 2 installation.)

> [16] 你的主 ROS 2 安装将作为本教程的底层环境。（请记住，底层环境不一定非得是主 ROS 2 安装。）

[17] Depending on how you installed ROS 2 (from source or binaries), and which platform you're on, your exact source command will vary:

> [17] 根据你安装 ROS 2 的方式（从源码安装还是二进制安装）以及你所使用的平台，具体的加载环境命令会有所不同：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source /opt/ros/jazzy/setup.bash
```

> **说明：** 加载系统安装的 ROS 2 Jazzy 主环境作为当前终端的底层环境。

[18] Consult the installation guide you followed if these commands don't work for you.

> [18] 如果这些命令对你不起作用，请查阅你所遵循的安装指南。

#### 1.3.2 Create a new directory

[19] Best practice is to create a new directory for every new workspace. The name doesn't matter, but it is helpful to have it indicate the purpose of the workspace. Let's choose the directory name `ros2_ws`, for "development workspace":

> [19] 最佳实践是为每个新工作空间创建一个新目录。名称无关紧要，但让名称表明工作空间的用途会很有帮助。让我们选择目录名 `ros2_ws`，表示“开发工作空间”：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ mkdir -p ~/ros2_ws/src
$ cd ~/ros2_ws/src
```

> **说明：** 递归创建 `~/ros2_ws/src` 目录并进入该目录准备存放包。

[20] Another best practice is to put any packages in your workspace into the `src` directory. The above code creates a `src` directory inside `ros2_ws` and then navigates into it.

> [20] 另一项最佳实践是将工作空间中的所有包都放入 `src` 目录中。上述代码在 `ros2_ws` 内部创建了一个 `src` 目录，然后进入该目录。

#### 1.3.3 Clone a sample repo

[21] Ensure you're still in the `ros2_ws/src` directory before you clone.

> [21] 在克隆之前，请确保你仍然位于 `ros2_ws/src` 目录中。

[22] In the rest of the beginner developer tutorials, you will create your own packages, but for now you will practice putting a workspace together using existing packages.

> [22] 在其余的初级开发者教程中，你将创建自己的包，但现在你将先使用现有的包来练习组装一个工作空间。

[23] If you went through the Beginner: CLI Tools tutorials, you'll be familiar with `turtlesim`, one of the packages in ros_tutorials（https://github.com/ros/ros_tutorials/）.

> [23] 如果你已经完成了“初级：CLI 工具”教程，你会对 `turtlesim` 很熟悉，它是 ros_tutorials（https://github.com/ros/ros_tutorials/） 中的包之一。

[24] A repo can have multiple branches. You need to check out the one that targets your installed ROS 2 distro. When you clone this repo, add the `-b` argument followed by that branch.

> [24] 一个仓库可以有多个分支。你需要检出针对你所安装 ROS 2 发行版的那个分支。克隆此仓库时，添加 `-b` 参数，后跟该分支名称。

[25] In the `ros2_ws/src` directory, run the following command:

> [25] 在 `ros2_ws/src` 目录中，运行以下命令：

```console
$ git clone https://github.com/ros/ros_tutorials.git -b jazzy
```

> **说明：** 克隆 `ros_tutorials` 仓库的 `jazzy` 分支到工作空间的 `src` 目录。

[26] Now `ros_tutorials` is cloned in your workspace. The `ros_tutorials` repository contains the `turtlesim` package, which we'll use in the rest of this tutorial. The other packages in this repository are not built because they contain a `COLCON_IGNORE` file.

> [26] 现在 `ros_tutorials` 已克隆到你的工作空间中。`ros_tutorials` 仓库包含 `turtlesim` 包，我们将在本教程的其余部分使用它。此仓库中的其他包不会被构建，因为它们包含一个 `COLCON_IGNORE` 文件。

[27] So far you have populated your workspace with a sample package, but it isn't a fully-functional workspace yet. You need to resolve the dependencies first and then build the workspace.

> [27] 到目前为止，你已经用示例包填充了你的工作空间，但它还不是一个功能完整的工作空间。你需要先解决依赖，然后再构建工作空间。

#### 1.3.4 Resolve dependencies

[28] Before building the workspace, you need to resolve the package dependencies. You may have all the dependencies already, but best practice is to check for dependencies every time you clone. You wouldn't want a build to fail after a long wait only to realize that you have missing dependencies.

> [28] 在构建工作空间之前，你需要解决包的依赖。你可能已经拥有了所有依赖，但最佳实践是在每次克隆后都检查依赖。你肯定不希望在漫长等待后构建失败，才发现自己缺少依赖。

[29] From the root of your workspace (`ros2_ws`), run the following command:

> [29] 在工作空间的根目录（`ros2_ws`）下，运行以下命令：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

[30] If you're still in the `src` directory with the `ros_tutorials` clone, make sure to run `cd ..` to move back up to the workspace (`ros2_ws`).

> [30] 如果你仍然位于包含 `ros_tutorials` 克隆的 `src` 目录中，请确保运行 `cd ..` 以返回上一级的工作空间目录（`ros2_ws`）。

```console
$ cd ..
$ rosdep install -i --from-path src --rosdistro jazzy -y
```

> **说明：** 返回工作空间根目录，并用 `rosdep` 自动安装 `src` 下包的缺失依赖。

[31] If you installed ROS 2 on Linux from source or the binary archive, you will need to use the rosdep command from their installation instructions. Here are the from-source rosdep section and the binary archive rosdep section.

> [31] 如果你在 Linux 上是从源码或二进制归档包安装的 ROS 2，你将需要使用它们各自安装说明中的 rosdep 命令。这里是从源码安装的 rosdep 部分和二进制归档包安装的 rosdep 部分。

[32] If you already have all your dependencies, the console will return:

> [32] 如果你已经拥有所有依赖，控制台将返回：

```text
#All required rosdeps installed successfully
```

> **说明：** 显示所有必需的 rosdep 依赖均已成功安装的确认提示。

[33] Packages declare their dependencies in the package.xml file (you will learn more about packages in the next tutorial). This command walks through those declarations and installs the ones that are missing. You can learn more about `rosdep` in another tutorial (coming soon).

> [33] 包在 package.xml 文件中声明它们的依赖（你将在下一个教程中了解更多关于包的知识）。此命令会遍历这些声明并安装缺失的依赖。你可以在另一篇教程中了解更多关于 `rosdep` 的内容（即将推出）。

#### 1.3.5 Build the workspace with colcon

[34] From the root of your workspace (`ros2_ws`), you can now build your packages using the command:

> [34] 在工作空间的根目录（`ros2_ws`）下，你现在可以使用以下命令构建你的包：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build
Starting >>> turtlesim
Finished <<< turtlesim [5.49s]

Summary: 1 package finished [5.58s]
```

> **说明：** 使用 `colcon build` 构建工作空间中的包，并输出 `turtlesim` 构建完成摘要。

**Note**

[35] Other useful arguments for `colcon build`:

> [35] `colcon build` 的其他实用参数：

[36] * `--packages-up-to` builds the package you want, plus all its dependencies, but not the whole workspace (saves time)

> [36] * `--packages-up-to` 构建你想要的包及其所有依赖，而不是整个工作空间（节省时间）

[37] * `--symlink-install` saves you from having to rebuild every time you tweak python scripts

> [37] * `--symlink-install` 使你不必在每次微调 python 脚本后都重新构建

[38] * `--event-handlers console_direct+` shows console output while building (can otherwise be found in the `log` directory)

> [38] * `--event-handlers console_direct+` 在构建时显示控制台输出（否则可以在 `log` 目录中找到）

[39] * `--executor sequential` processes the packages one by one instead of using parallelism

> [39] * `--executor sequential` 逐个处理包，而不是使用并行处理

[40] Once the build is finished, enter the command in the workspace root (`~/ros2_ws`). You will see that colcon has created new directories:

> [40] 构建完成后，在工作空间根目录（`~/ros2_ws`）中输入该命令。你将看到 colcon 创建了新的目录：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ ls
build  install  log  src
```

> **说明：** 列出工作空间根目录，验证 colcon 已生成 `build`、`install`、`log` 目录。

[41] The `install` directory is where your workspace's setup files are, which you can use to source your overlay.

> [41] `install` 目录是存放你工作空间环境设置文件的地方，你可以使用这些文件来加载你的覆盖层环境。

#### 1.3.6 Source the overlay

[42] Before sourcing the overlay, it is very important that you open a new terminal, separate from the one where you built the workspace. Sourcing an overlay in the same terminal where you built, or likewise building where an overlay is sourced, may create complex issues.

> [42] 在加载覆盖层环境之前，非常重要的一点是打开一个新终端，与你构建工作空间的那个终端分开。在构建工作空间的同一个终端中加载覆盖层环境，或者在已加载覆盖层环境的终端中进行构建，都可能引发复杂的问题。

[43] In the new terminal, source your main ROS 2 environment as the "underlay", so you can build the overlay "on top of" it:

> [43] 在新终端中，加载你的主 ROS 2 环境作为“底层环境”，以便你可以在其“之上”叠加覆盖层：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source /opt/ros/jazzy/setup.bash
```

> **说明：** 在新终端中加载系统主 ROS 2 Jazzy 安装的底层环境。

[44] Go into the root of your workspace:

> [44] 进入你的工作空间根目录：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws
```

> **说明：** 切换到用户工作空间根目录 `~/ros2_ws`。

[45] In the root, source your overlay:

> [45] 在根目录中，加载你的覆盖层环境：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/local_setup.bash
```

> **说明：** 加载工作空间的 `local_setup.bash`，将覆盖层中的包叠加到当前环境。

**Note**

[46] Sourcing the `local_setup` of the overlay will only add the packages available in the overlay to your environment. `setup` sources the overlay as well as the underlay it was created in, allowing you to utilize both workspaces.

> [46] 加载覆盖层的 `local_setup` 只会将覆盖层中可用的包添加到你的环境中。`setup` 则会同时加载覆盖层以及创建该覆盖层时所基于的底层环境，使你可以同时使用两个工作空间。

[47] So, sourcing your main ROS 2 installation's `setup` and then the `ros2_ws` overlay's `local_setup`, like you just did, is the same as just sourcing `ros2_ws`'s `setup`, because that includes the environment of its underlay.

> [47] 因此，像你刚才那样先加载主 ROS 2 安装的 `setup`，再加载 `ros2_ws` 覆盖层的 `local_setup`，与直接加载 `ros2_ws` 的 `setup` 效果相同，因为后者已经包含了其底层环境的配置。

[48] Now you can run the `turtlesim` package from the overlay:

> [48] 现在你可以从覆盖层运行 `turtlesim` 包了：

```console
$ ros2 run turtlesim turtlesim_node
```

> **说明：** 从已加载的覆盖层环境中启动 `turtlesim` 包的 `turtlesim_node` 节点。

[49] But how can you tell that this is the overlay turtlesim running, and not your main installation's turtlesim?

> [49] 但你怎么知道现在运行的是覆盖层里的 turtlesim，而不是主安装里的 turtlesim 呢？

[50] Let's modify turtlesim in the overlay so you can see the effects:

> [50] 让我们修改覆盖层中的 turtlesim，这样你就能看到效果：

[51] * You can modify and rebuild packages in the overlay separately from the underlay.

> [51] * 你可以独立于底层环境，在覆盖层中修改并重新构建包。

[52] * The overlay takes precedence over the underlay.

> [52] * 覆盖层的优先级高于底层环境。

#### 1.3.7 Modify the overlay

[53] You can modify `turtlesim` in your overlay by editing the title bar on the turtlesim window. To do this, locate the `turtle_frame.cpp` file in `~/ros2_ws/src/ros_tutorials/turtlesim/src`. Open `turtle_frame.cpp` with your preferred text editor.

> [53] 你可以通过编辑 turtlesim 窗口的标题栏来修改覆盖层中的 `turtlesim`。为此，在 `~/ros2_ws/src/ros_tutorials/turtlesim/src` 中找到 `turtle_frame.cpp` 文件。用你喜欢的文本编辑器打开 `turtle_frame.cpp`。

[54] Find the function `setWindowTitle("TurtleSim");`, change the value `"TurtleSim"` to `"MyTurtleSim"`, and save the file.

> [54] 找到函数 `setWindowTitle("TurtleSim");`，将值 `"TurtleSim"` 改为 `"MyTurtleSim"`，然后保存文件。

[55] Return to the first terminal where you ran `colcon build` earlier and run it again.

> [55] 返回之前运行 `colcon build` 的第一个终端，再次运行该命令。

[56] Return to the second terminal (where the overlay is sourced) and run turtlesim again:

> [56] 返回第二个终端（已加载覆盖层环境的终端），再次运行 turtlesim：

```console
$ ros2 run turtlesim turtlesim_node
```

> **说明：** 在覆盖层终端重新启动 `turtlesim_node`，验证窗口标题已变为 `MyTurtleSim`。

[57] You will see the title bar on the turtlesim window now says "MyTurtleSim".

> [57] 你会看到 turtlesim 窗口的标题栏现在显示为“MyTurtleSim”。

> 〔原文此处有图：images/overlay.png〕

[58] Even though your main ROS 2 environment was sourced in this terminal earlier, the overlay of your `ros2_ws` environment takes precedence over the contents of the underlay.

> [58] 即使你的主 ROS 2 环境早先已在此终端中加载环境，你的 `ros2_ws` 覆盖层环境的优先级仍然高于底层环境的内容。

[59] To see that your underlay is still intact, open a brand new terminal and source only your ROS 2 installation. Run turtlesim again:

> [59] 为了确认你的底层环境仍然完好无损，打开一个全新的终端，只加载你的 ROS 2 安装环境。再次运行 turtlesim：

```console
$ ros2 run turtlesim turtlesim_node
```

> **说明：** 在仅加载底层环境的终端启动 `turtlesim_node`，验证底层包未受影响。

> 〔原文此处有图：images/underlay.png〕

[60] You can see that modifications in the overlay did not actually affect anything in the underlay.

> [60] 你可以看到，覆盖层中的修改实际上并没有影响底层环境中的任何内容。

### 1.4 Summary

[61] In this tutorial, you sourced your main ROS 2 distro install as your underlay, and created an overlay by cloning and building packages in a new workspace. The overlay gets prepended to the path, and takes precedence over the underlay, as you saw with your modified turtlesim.

> [61] 在本教程中，你加载了主 ROS 2 发行版安装作为底层环境，并通过在新工作空间中克隆和构建包创建了一个覆盖层。覆盖层会被添加到路径最前面，并且优先级高于底层环境，正如你在修改后的 turtlesim 中所看到的那样。

[62] Using overlays is recommended for working on a small number of packages, so you don't have to put everything in the same workspace and rebuild a huge workspace on every iteration.

> [62] 建议在开发少量包时使用覆盖层，这样你就不必把所有东西都放在同一个工作空间中，并在每次迭代时重新构建一个庞大的工作空间。

### 1.5 Next steps

[63] Now that you understand the details behind creating, building and sourcing your own workspace, you can learn how to create your own packages.

> [63] 既然你已经理解了创建、构建和加载自己工作空间环境的细节，接下来你可以学习如何创建自己的包。## 2. Creating your first ROS 2 package

## 2. Creating your first ROS 2 package

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.html

[1] **Goal:** Create a new package using either CMake or Python, and run its executable.

> [1] **目标：** 使用 CMake 或 Python 创建一个新包，并运行其可执行文件。

[2] **Tutorial level:** Beginner

> [2] **教程难度：** 初级

[3] **Time:** 15 minutes

> [3] **耗时：** 15 分钟

### 2.1 Background

#### 2.1.1 What is a ROS 2 package?

[4] A package is an organizational unit for your ROS 2 code. If you want to be able to install your code or share it with others, then you'll need it organized in a package. With packages, you can release your ROS 2 work and allow others to build and use it easily.

> [4] 包是 ROS 2 代码的组织单元。如果你希望能够安装自己的代码或与他人共享，就需要将其组织在一个包中。借助包，你可以发布自己的 ROS 2 作品，让他人轻松构建和使用。

[5] Package creation in ROS 2 uses ament as its build system and colcon as its build tool. You can create a package using either CMake or Python, which are officially supported, though other build types do exist.

> [5] ROS 2 中的包创建使用 ament 作为构建系统，使用 colcon 作为构建工具。你可以使用官方支持的 CMake 或 Python 来创建包，不过也存在其他构建类型。

#### 2.1.2 What makes up a ROS 2 package?

[6] ROS 2 Python and CMake packages each have their own minimum required contents:

> [6] ROS 2 的 Python 包和 CMake 包各自有其最基本的必需内容：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

[7] * `package.xml` file containing meta information about the package

> [7] * `package.xml` 文件，包含关于该包的元信息

[8] * `resource/` marker file for the package

> [8] * `resource/` 该包的标记文件

[9] * `setup.cfg` is required when a package has executables, so `ros2 run` can find them

> [9] * 当包包含可执行文件时需要 `setup.cfg`，以便 `ros2 run` 能够找到它们

[10] * `setup.py` containing instructions for how to install the package

> [10] * `setup.py` 包含如何安装该包的说明

[11] * `package_name` - a directory with the same name as your package, used by ROS 2 tools to find your package, contains `__init__.py`

> [11] * `package_name` —— 与包同名的目录，供 ROS 2 工具查找你的包，其中包含 `__init__.py`

[12] The simplest possible package may have a file structure that looks like:

> [12] 最简单的包可能具有如下所示的文件结构：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
my_package/
      package.xml
      resource/my_package
      setup.cfg
      setup.py
      my_package/
```

> **说明：** 展示最简 ROS 2 Python 包所需的标准目录与文件结构。

#### 2.1.3 Packages in a workspace

[13] A single workspace can contain as many packages as you want, each in their own folder. You can also have packages of different build types in one workspace (CMake, Python, etc.). You cannot have nested packages.

> [13] 单个工作空间可以包含任意数量的包，每个包位于各自的文件夹中。你也可以在同一个工作空间中拥有不同构建类型的包（CMake、Python 等）。你不能拥有嵌套的包。

[14] Best practice is to have a `src` folder within your workspace, and to create your packages in there. This keeps the top level of the workspace "clean".

> [14] 最佳实践是在工作空间内设置一个 `src` 文件夹，并在其中创建你的包。这样可以保持工作空间的顶层目录“整洁”。

[15] A trivial workspace might look like:

> [15] 一个简单的工作空间可能如下所示：

```console
workspace_folder/
    src/
      cpp_package_1/
          CMakeLists.txt
          include/cpp_package_1/
          package.xml
          src/

      py_package_1/
          package.xml
          resource/py_package_1
          setup.cfg
          setup.py
          py_package_1/
      ...
      cpp_package_n/
          CMakeLists.txt
          include/cpp_package_n/
          package.xml
          src/
```

> **说明：** 展示包含多个 C++ 与 Python 包的工作空间典型目录布局。

### 2.2 Prerequisites

[16] You should have a ROS 2 workspace after following the instructions in the previous tutorial. You will create your package in this workspace.

> [16] 按照上一个教程的说明操作后，你应该已经拥有一个 ROS 2 工作空间。你将在这个工作空间中创建你的包。

### 2.3 Tasks

#### 2.3.1 Create a package

[17] First, source your ROS 2 installation.

> [17] 首先，加载你的 ROS 2 安装环境。

[18] Let's use the workspace you created in the previous tutorial, `ros2_ws`, for your new package.

> [18] 让我们使用你在上一个教程中创建的工作空间 `ros2_ws` 来存放你的新包。

[19] Make sure you are in the `src` folder before running the package creation command.

> [19] 在运行创建包的命令之前，请确保你位于 `src` 文件夹中。

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws/src
```

> **说明：** 切换到工作空间的 `src` 目录准备创建新包。

[20] The command syntax for creating a new package in ROS 2 is:

> [20] 在 ROS 2 中创建新包的命令语法是：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 <package_name>
```

> **说明：** 展示使用 `ament_python` 和 `Apache-2.0` 许可证创建包的通用语法。

[21] For this tutorial, you will use the optional arguments `--node-name` and `--license`. `--node-name` option creates a simple Hello World type executable in the package, and `--license` declares the license information for the package.

> [21] 在本教程中，你将使用可选参数 `--node-name` 和 `--license`。`--node-name` 选项会在包中创建一个简单的 Hello World 类型可执行文件，`--license` 则声明该包的许可证信息。

[22] Enter the following command in your terminal:

> [22] 在终端中输入以下命令：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 --node-name my_node my_package
```

> **说明：** 创建名为 `my_package` 的 Python 包并附带示例节点 `my_node`。

[23] You will now have a new folder within your workspace's `src` directory called `my_package`.

> [23] 现在，你的工作空间的 `src` 目录中会多出一个名为 `my_package` 的新文件夹。

[24] After running the command, your terminal will return the message:

> [24] 运行该命令后，你的终端将返回如下信息：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
going to create a new package
package name: my_package
destination directory: /home/user/ros2_ws/src
package format: 3
version: 0.0.0
description: TODO: Package description
maintainer: ['<name> <email>']
licenses: ['Apache-2.0']
build type: ament_python
dependencies: []
node_name: my_node
creating folder ./my_package
creating ./my_package/package.xml
creating source folder
creating folder ./my_package/my_package
creating ./my_package/setup.py
creating ./my_package/setup.cfg
creating folder ./my_package/resource
creating ./my_package/resource/my_package
creating ./my_package/my_package/__init__.py
creating folder ./my_package/test
creating ./my_package/test/test_copyright.py
creating ./my_package/test/test_flake8.py
creating ./my_package/test/test_pep257.py
creating ./my_package/my_package/my_node.py
```

> **说明：** 显示创建 `my_package` 时的配置摘要及自动生成的全部目录和文件列表。

[25] You can see the automatically generated files for the new package.

> [25] 你可以看到为新包自动生成的文件。

#### 2.3.2 Build a package

[26] Putting packages in a workspace is especially valuable because you can build many packages at once by running `colcon build` in the workspace root. Otherwise, you would have to build each package individually.

> [26] 将包放入工作空间尤其有价值，因为你只需在工作空间根目录运行 `colcon build`，就可以一次性构建多个包。否则，你就必须逐个构建每个包。

[27] Return to the root of your workspace:

> [27] 返回你的工作空间根目录：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws
```

> **说明：** 切换回工作空间根目录 `~/ros2_ws`。

[28] Now you can build your packages:

> [28] 现在你可以构建你的包了：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build
```

> **说明：** 使用 `colcon build` 构建工作空间内的所有包。

[29] Recall from the last tutorial that you also have the `ros_tutorials` packages in your `ros2_ws`. You might have noticed that running `colcon build` also built the `turtlesim` package. That's fine when you only have a few packages in your workspace, but when there are many packages, `colcon build` can take a long time.

> [29] 回想上一个教程，你的 `ros2_ws` 中还有 `ros_tutorials` 包。你可能注意到，运行 `colcon build` 时也构建了 `turtlesim` 包。当工作空间里只有几个包时这没问题，但当包很多时，`colcon build` 可能会花费很长时间。

[30] To build only the `my_package` package next time, you can run:

> [30] 下次如果只想构建 `my_package` 这一个包，你可以运行：

```console
$ colcon build --packages-select my_package
```

> **说明：** 使用 `--packages-select` 仅构建工作空间中的 `my_package` 包。

#### 2.3.3 Source the setup file

[31] To use your new package and executable, first open a new terminal and source your main ROS 2 installation.

> [31] 要使用你的新包和可执行文件，请先打开一个新终端并加载你的主 ROS 2 安装环境。

[32] Then, from inside the `ros2_ws` directory, run the following command to source your workspace:

> [32] 然后，在 `ros2_ws` 目录内运行以下命令来加载你的工作空间环境：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/local_setup.bash
```

> **说明：** 加载工作空间的 `local_setup.bash` 以使新构建的包生效。

[33] Now that your workspace has been added to your path, you will be able to use your new package's executables.

> [33] 现在你的工作空间已添加到路径中，你将能够使用新包的可执行文件了。

#### 2.3.4 Use the package

[34] To run the executable you created using the `--node-name` argument during package creation, enter the command:

> [34] 要运行你在创建包时通过 `--node-name` 参数创建的可执行文件，请输入命令：

```console
$ ros2 run my_package my_node
```

> **说明：** 运行 `my_package` 包中的 `my_node` 可执行文件。

[35] Which will return a message to your terminal:

> [35] 它将在终端返回一条消息：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
Hi from my_package.
```

> **说明：** 显示 `my_node` 成功运行后在终端打印的问候语输出。

#### 2.3.5 Examine package contents

[36] Inside `ros2_ws/src/my_package`, you will see the files and folders that `ros2 pkg create` automatically generated:

> [36] 在 `ros2_ws/src/my_package` 内部，你会看到 `ros2 pkg create` 自动生成的文件和文件夹：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
my_package  package.xml  resource  setup.cfg  setup.py  test
```

> **说明：** 列出 `my_package` 目录下由工具自动生成的子目录与配置文件。

[37] `my_node.py` is inside the `my_package` directory. This is where all your custom Python nodes will go in the future.

> [37] `my_node.py` 位于 `my_package` 目录中。以后你所有自定义的 Python 节点都将放在这里。

#### 2.3.6 Customize package.xml

[38] You may have noticed in the return message after creating your package that the fields `description` and `license` contain `TODO` notes. That's because the package description and license declaration are not automatically set, but are required if you ever want to release your package. The `maintainer` field may also need to be filled in.

> [38] 你可能在创建包后的返回消息中注意到，`description` 和 `license` 字段包含 `TODO` 提示。这是因为包的描述和许可证声明不会自动设置，但如果你日后想要发布包，这些字段是必需的。`maintainer` 字段可能也需要填写。

[39] From `ros2_ws/src/my_package`, open `package.xml` using your preferred text editor:

> [39] 在 `ros2_ws/src/my_package` 中，用你喜欢的文本编辑器打开 `package.xml`：

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```xml
<?xml version="1.0"?>
<?xml-model
   href="http://download.ros.org/schema/package_format3.xsd"
   schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
 <name>my_package</name>
 <version>0.0.0</version>
 <description>TODO: Package description</description>
 <maintainer email="user@todo.todo">user</maintainer>
 <license>TODO: License declaration</license>

 <test_depend>ament_copyright</test_depend>
 <test_depend>ament_flake8</test_depend>
 <test_depend>ament_pep257</test_depend>
 <test_depend>python3-pytest</test_depend>

 <export>
   <build_type>ament_python</build_type>
 </export>
</package>
```

> **说明：** 展示新生成 Python 包的默认 `package.xml` 元信息与测试依赖配置。

[40] Input your name and email on the `maintainer` line if it hasn't been automatically populated for you. Then, edit the `description` line to summarize the package:

> [40] 如果 `maintainer` 行尚未为你自动填充，请在该行输入你的姓名和邮箱。然后编辑 `description` 行以概括该包：

```xml
<description>Beginner client libraries tutorials practice package</description>
```

> **说明：** 将 `package.xml` 中的包描述修改为初级客户端库练习包说明。

[41] Then, update the `license` line. You can read more about open source licenses here（https://opensource.org/licenses/alphabetical）. Since this package is only for practice, it's safe to use any license. We'll use `Apache-2.0`:

> [41] 接着更新 `license` 行。你可以在这里（https://opensource.org/licenses/alphabetical）阅读更多关于开源许可证的内容。由于这个包仅用于练习，使用任何许可证都是安全的。我们将使用 `Apache-2.0`：

```xml
<license>Apache-2.0</license>
```

> **说明：** 将 `package.xml` 中的开源许可证声明设置为 `Apache-2.0`。

[42] Don't forget to save once you're done editing.

> [42] 编辑完成后别忘了保存。

[43] Below the license tag, you will see some tag names ending with `_depend`. This is where your `package.xml` would list its dependencies on other packages, for colcon to search for. `my_package` is simple and doesn't have any dependencies, but you will see this space being utilized in upcoming tutorials.

> [43] 在 license 标签下方，你会看到一些以 `_depend` 结尾的标签名。这是你的 `package.xml` 用来列出对其他包依赖的地方，供 colcon 搜索。`my_package` 很简单，没有任何依赖，但在接下来的教程中你会看到这个区域被使用。

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

[44] The `setup.py` file contains the same description, maintainer and license fields as `package.xml`, so you need to set those as well. They need to match exactly in both files. The version and name (`package_name`) also need to match exactly, and should be automatically populated in both files.

> [44] `setup.py` 文件包含与 `package.xml` 相同的 description、maintainer 和 license 字段，因此你也需要设置它们。这两个文件中的相应字段必须完全一致。version 和 name（`package_name`）也必须完全一致，并且应该已在两个文件中自动填充。

[45] Open `setup.py` with your preferred text editor.

> [45] 用你喜欢的文本编辑器打开 `setup.py`。

```python
from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
 name=package_name,
 version='0.0.0',
 packages=find_packages(exclude=['test']),
 data_files=[
     ('share/ament_index/resource_index/packages',
             ['resource/' + package_name]),
     ('share/' + package_name, ['package.xml']),
   ],
 install_requires=['setuptools'],
 zip_safe=True,
 maintainer='TODO',
 maintainer_email='TODO',
 description='TODO: Package description',
 license='TODO: License declaration',
 tests_require=['pytest'],
 entry_points={
     'console_scripts': [
             'my_node = my_py_pkg.my_node:main'
     ],
   },
)
```

> **说明：** 展示 `setup.py` 的完整模板，包含包元信息与 `console_scripts` 入口点。

[46] Edit the `maintainer`, `maintainer_email`, and `description` lines to match `package.xml`.

> [46] 编辑 `maintainer`、`maintainer_email` 和 `description` 行，使其与 `package.xml` 一致。

[47] Don't forget to save the file.

> [47] 别忘了保存文件。

### 2.4 Summary

[48] You've created a package to organize your code and make it easy to use for others.

> [48] 你已经创建了一个包来组织你的代码，使其易于被他人使用。

[49] Your package was automatically populated with the necessary files, and then you used colcon to build it so you can use its executables in your local environment.

> [49] 你的包自动生成了必要的文件，随后你使用 colcon 构建了它，以便在本地环境中使用它的可执行文件。

### 2.5 Next steps

[50] Next, let's add something meaningful to a package. You'll start with a simple publisher/subscriber system, which you can choose to write in either C++ or Python.

> [50] 接下来，让我们向包中添加一些有实际意义的内容。你将从一个简单的发布者/订阅者系统开始，可以选择用 C++ 或 Python 编写。## 3. Using parameters in a class (Python)

## 3. Using parameters in a class (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Using-Parameters-In-A-Class-Python.html

[1] **Goal:** Create and run a class with ROS parameters using Python.

> [1] **目标：** 使用 Python 创建并运行一个带有 ROS 参数的类。

[2] **Tutorial level:** Beginner

> [2] **教程难度：** 初级

[3] **Time:** 20 minutes

> [3] **耗时：** 20 分钟

### 3.1 Background

[4] When making your own nodes you will sometimes need to add parameters that can be set from the launch file.

> [4] 在编写自己的节点时，有时你需要添加可以从启动文件设置的参数。

[5] This tutorial will show you how to create those parameters in a Python class, and how to set them in a launch file.

> [5] 本教程将向你展示如何在 Python 类中创建这些参数，以及如何在启动文件中设置它们。

### 3.2 Prerequisites

[6] In previous tutorials, you learned how to create a workspace and create a package. You have also learned about parameters and their function in a ROS 2 system.

> [6] 在之前的教程中，你已经学习了如何创建工作空间和创建包。你也了解了参数及其在 ROS 2 系统中的作用。

### 3.3 Tasks

#### 3.3.1 Create a package

[7] Open a new terminal and source your ROS 2 installation so that `ros2` commands will work.

> [7] 打开一个新终端并加载你的 ROS 2 安装环境，以便 `ros2` 命令能够正常工作。

[8] Follow these instructions to create a new workspace named `ros2_ws`.

> [8] 按照这些说明创建一个名为 `ros2_ws` 的新工作空间。

[9] Recall that packages should be created in the `src` directory, not the root of the workspace. Navigate into `ros2_ws/src` and create a new package:

> [9] 请记住，包应该创建在 `src` 目录中，而不是工作空间的根目录。进入 `ros2_ws/src` 并创建一个新包：

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 python_parameters --dependencies rclpy
```

> **说明：** 创建依赖 `rclpy` 的 `python_parameters` Python 包并声明 Apache-2.0 许可证。

[10] Your terminal will return a message verifying the creation of your package `python_parameters` and all its necessary files and folders.

> [10] 你的终端将返回一条消息，确认已创建包 `python_parameters` 及其所有必需的文件和文件夹。

[11] The `--dependencies` argument will automatically add the necessary dependency lines to `package.xml`.

> [11] `--dependencies` 参数会自动将所需的依赖行添加到 `package.xml` 中。

##### 3.3.1.1 Update `package.xml`

[12] Because you used the `--dependencies` option during package creation, you don't have to manually add dependencies to `package.xml`.

> [12] 由于你在创建包时使用了 `--dependencies` 选项，你不必手动向 `package.xml` 添加依赖。

[13] As always, though, make sure to add the description, maintainer email and name, and license information to `package.xml`.

> [13] 不过和往常一样，请确保在 `package.xml` 中添加描述、维护者邮箱和姓名以及许可证信息。

```xml
<description>Python parameter tutorial</description>
<maintainer email="you@email.com">Your Name</maintainer>
<license>Apache-2.0</license>
```

> **说明：** 在 `package.xml` 中填写包的描述、维护者信息与开源许可证。

#### 3.3.2 Write the Python node

[14] Inside the `ros2_ws/src/python_parameters/python_parameters` directory, create a new file called `python_parameters_node.py` and paste the following code within:

> [14] 在 `ros2_ws/src/python_parameters/python_parameters` 目录内，创建一个名为 `python_parameters_node.py` 的新文件，并将以下代码粘贴进去：

```python
import rclpy
from rclpy.node import Node

class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        self.declare_parameter('my_parameter', 'world')

        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        my_param = self.get_parameter('my_parameter').get_parameter_value().string_value

        self.get_logger().info('Hello %s!' % my_param)

        my_new_param = rclpy.parameter.Parameter(
            'my_parameter',
            rclpy.Parameter.Type.STRING,
            'world'
        )
        all_new_parameters = [my_new_param]
        self.set_parameters(all_new_parameters)

def main():
    rclpy.init()
    node = MinimalParam()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
```

> **说明：** 定义声明并定时读取、打印再重置 `my_parameter` 参数的 Python 节点。

##### 3.3.2.1 Examine the code

[15] The `import` statements at the top are used to import the package dependencies.

> [15] 顶部的 `import` 语句用于导入包的依赖。

[16] The next piece of code creates the class and the constructor. The line `self.declare_parameter('my_parameter', 'world')` of the constructor creates a parameter with the name `my_parameter` and a default value of `world`. The parameter type is inferred from the default value, so in this case it would be set to a string type.

> [16] 接下来的一段代码创建了类和构造函数。构造函数中的 `self.declare_parameter('my_parameter', 'world')` 这一行创建了一个名为 `my_parameter`、默认值为 `world` 的参数。参数类型是根据默认值推断的，因此在这里它会被设为字符串类型。

[17] Next the `timer` is initialized with a period of 1, which causes the `timer_callback` function to be executed once a second.

> [17] 接着，以 1 秒为周期初始化了 `timer`，这会使 `timer_callback` 函数每秒执行一次。

```python
class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        self.declare_parameter('my_parameter', 'world')

        self.timer = self.create_timer(1, self.timer_callback)
```

> **说明：** 展示节点构造函数中声明默认字符串参数并创建 1 秒定时器的代码。

[18] The first line of our `timer_callback` function gets the parameter `my_parameter` from the node, and stores it in `my_param`. Next the `get_logger` function ensures the event is logged. The `set_parameters` function then sets the parameter `my_parameter` back to the default string value `world`.

> [18] `timer_callback` 函数的第一行从节点获取参数 `my_parameter`，并将其存储在 `my_param` 中。接着 `get_logger` 函数确保该事件被记录到日志中。然后 `set_parameters` 函数将参数 `my_parameter` 重新设回默认字符串值 `world`。

[19] In the case that the user changed the parameter externally, this ensures it is always reset back to the original.

> [19] 如果用户在外部更改了该参数，这能确保它总是被重置回原始值。

```python
def timer_callback(self):
    my_param = self.get_parameter('my_parameter').get_parameter_value().string_value

    self.get_logger().info('Hello %s!' % my_param)

    my_new_param = rclpy.parameter.Parameter(
        'my_parameter',
        rclpy.Parameter.Type.STRING,
        'world'
    )
    all_new_parameters = [my_new_param]
    self.set_parameters(all_new_parameters)
```

> **说明：** 展示定时回调函数读取并打印参数值后，将参数重置回 `world` 的逻辑。

[20] Following the `timer_callback` is our `main`. Here ROS 2 is initialized, an instance of the `MinimalParam` class is constructed, and `rclpy.spin` starts processing data from the node.

> [20] 紧跟在 `timer_callback` 之后的是我们的 `main` 函数。这里初始化了 ROS 2，构造了一个 `MinimalParam` 类的实例，并且 `rclpy.spin` 开始处理来自该节点的数据。

```python
def main():
    rclpy.init()
    node = MinimalParam()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
```

> **说明：** 展示初始化 ROS 2、实例化节点并调用 `rclpy.spin` 循环运行的主函数。

###### 3.3.2.1.1 (Optional) Add ParameterDescriptor

[21] Optionally, you can set a descriptor for the parameter. Descriptors allow you to specify a text description of the parameter and its constraints, like making it read-only, specifying a range, etc. For that to work, the `__init__` code has to be changed to:

> [21] 作为可选项，你可以为参数设置一个描述符。描述符允许你为参数指定文本说明及其约束，例如将其设为只读、指定取值范围等。为了实现这一点，需要将 `__init__` 代码修改为：

```python
# ...

class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        from rcl_interfaces.msg import ParameterDescriptor
        my_parameter_descriptor = ParameterDescriptor(description='This parameter is mine!')

        self.declare_parameter('my_parameter', 'world', my_parameter_descriptor)

        self.timer = self.create_timer(1, self.timer_callback)
```

> **说明：** 在构造函数中创建 `ParameterDescriptor` 并将其绑定到 `my_parameter` 声明。

[22] Since we are importing `rcl_interfaces`, we need to add the dependency to `package.xml` to avoid any dependency issue in the future:

> [22] 由于我们导入了 `rcl_interfaces`，需要在 `package.xml` 中添加该依赖，以避免将来出现任何依赖问题：

```xml
# ...

<depend>rclpy</depend>
<depend>rcl_interfaces</depend>
```

> **说明：** 在 `package.xml` 中添加对 `rcl_interfaces` 包的依赖声明。

[23] The rest of the code remains the same. Once you run the node, you can then run `ros2 param describe /minimal_param_node my_parameter` to see the type and description.

> [23] 其余代码保持不变。一旦你运行了该节点，就可以运行 `ros2 param describe /minimal_param_node my_parameter` 来查看参数的类型和描述。

##### 3.3.2.2 Add an entry point

[24] Open the `setup.py` file. Again, match the `maintainer`, `maintainer_email`, `description` and `license` fields to your `package.xml`:

> [24] 打开 `setup.py` 文件。同样地，将 `maintainer`、`maintainer_email`、`description` 和 `license` 字段与你的 `package.xml` 保持一致：

```python
maintainer='YourName',
maintainer_email='you@email.com',
description='Python parameter tutorial',
license='Apache-2.0',
```

> **说明：** 在 `setup.py` 中同步填写维护者、邮箱、描述与许可证字段。

[25] Add the following line within the `console_scripts` brackets of the `entry_points` field:

> [25] 在 `entry_points` 字段的 `console_scripts` 方括号内添加以下一行：

```python
entry_points={
    'console_scripts': [
        'minimal_param_node = python_parameters.python_parameters_node:main',
    ],
},
```

> **说明：** 在 `setup.py` 的 `console_scripts` 中注册 `minimal_param_node` 可执行入口点。

[26] Don't forget to save.

> [26] 别忘了保存。

#### 3.3.3 Build and run

[27] It's good practice to run `rosdep` in the root of your workspace (`ros2_ws`) to check for missing dependencies before building:

> [27] 在构建之前，在工作空间根目录（`ros2_ws`）运行 `rosdep` 以检查缺失的依赖是一个好习惯：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ rosdep install -i --from-path src --rosdistro jazzy -y
```

> **说明：** 使用 `rosdep` 检查并安装工作空间 `src` 目录下包的缺失依赖。

[28] Navigate back to the root of your workspace, `ros2_ws`, and build your new package:

> [28] 返回你的工作空间根目录 `ros2_ws`，并构建你的新包：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build --packages-select python_parameters
```

> **说明：** 使用 `colcon build` 仅构建新创建的 `python_parameters` 包。

[29] Open a new terminal, navigate to `ros2_ws`, and source the setup files:

> [29] 打开一个新终端，进入 `ros2_ws`，并加载环境设置文件：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/setup.bash
```

> **说明：** 加载工作空间的 `setup.bash` 以将新构建的包加入当前终端环境。

[30] Now run the node. The terminal should return `Hello world!` every second:

> [30] 现在运行该节点。终端应该每秒返回一次 `Hello world!`：

```console
$ ros2 run python_parameters minimal_param_node
[INFO] [parameter_node]: Hello world!
```

> **说明：** 运行 `minimal_param_node` 节点，验证其每秒输出 `Hello world!` 日志。

[31] Now you can see the default value of your parameter, but you want to be able to set it yourself. There are two ways to accomplish this.

> [31] 现在你可以看到参数的默认值，但你希望能够自己设置它。有两种方法可以实现这一点。

##### 3.3.3.1 Change via the console

[32] This part will use the knowledge you have gained from the tutorial about parameters and apply it to the node you have just created.

> [32] 这一部分将运用你从参数教程中学到的知识，并将其应用到你刚刚创建的节点上。

[33] Make sure the node is running:

> [33] 确保该节点正在运行：

```console
$ ros2 run python_parameters minimal_param_node
```

> **说明：** 保持 `minimal_param_node` 节点运行以供后续命令行修改参数。

[34] Open another terminal, source the setup files from inside `ros2_ws` again, and enter the following line:

> [34] 打开另一个终端，再次在 `ros2_ws` 内加载环境设置文件，然后输入以下命令行：

```console
$ ros2 param list
```

> **说明：** 列出当前所有运行节点的参数以确认 `my_parameter` 已注册。

[35] There you will see the custom parameter `my_parameter`. To change it, simply run the following line in the console:

> [35] 在那里你会看到自定义参数 `my_parameter`。要更改它，只需在控制台中运行以下命令：

```console
$ ros2 param set /minimal_param_node my_parameter earth
```

> **说明：** 通过命令行将 `/minimal_param_node` 的 `my_parameter` 参数动态设为 `earth`。

[36] You know it went well if you get the output `Set parameter successful`. If you look at the other terminal, you should see the output change to `[INFO] [minimal_param_node]: Hello earth!`

> [36] 如果得到 `Set parameter successful` 的输出，就说明操作成功了。如果你查看另一个终端，应该会看到输出变为 `[INFO] [minimal_param_node]: Hello earth!`

[37] Since the node afterwards set the parameter back to `world`, further outputs show `[INFO] [minimal_param_node]: Hello world!`

> [37] 由于该节点随后会将参数设回 `world`，后续的输出会显示 `[INFO] [minimal_param_node]: Hello world!`

##### 3.3.3.2 Change via a launch file

[38] You can also set parameters in a launch file, but first you will need to add a launch directory. Inside the `ros2_ws/src/python_parameters/` directory, create a new directory called `launch`. In there, create a new file called `python_parameters_launch.py`

> [38] 你也可以在启动文件中设置参数，但首先需要添加一个 launch 目录。在 `ros2_ws/src/python_parameters/` 目录内，创建一个名为 `launch` 的新目录。在其中创建一个名为 `python_parameters_launch.py` 的新文件

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='python_parameters',
            executable='minimal_param_node',
            name='custom_minimal_param_node',
            output='screen',
            emulate_tty=True,
            parameters=[
                {'my_parameter': 'earth'}
            ]
        )
    ])
```

> **说明：** 编写启动文件以自定义节点名启动节点，并将 `my_parameter` 初始值设为 `earth`。

[39] Here you can see that we set `my_parameter` to `earth` when we launch our node `parameter_node`. By adding the two lines below, we ensure our output is printed in our console.

> [39] 在这里你可以看到，在启动节点 `parameter_node` 时，我们将 `my_parameter` 设置为了 `earth`。通过添加下面这两行，我们确保输出会打印到控制台中。

```console
output="screen",
emulate_tty=True,
```

> **说明：** 配置 `output` 与 `emulate_tty` 使启动文件运行的节点日志直接打印到终端。

[40] Now open the `setup.py` file. Add the `import` statements to the top of the file, and the other new statement to the `data_files` parameter to include all launch files:

> [40] 现在打开 `setup.py` 文件。在文件顶部添加 `import` 语句，并将另一条新语句添加到 `data_files` 参数中，以包含所有启动文件：

```python
import os
from glob import glob

# ...

setup(
  # ...
  data_files=[
      # ...
      (os.path.join('share', package_name, 'launch'), glob('launch/*')),
    ]
  )
```

> **说明：** 在 `setup.py` 的 `data_files` 中配置安装 `launch/` 目录下的所有启动文件。

[41] Open a console and navigate to the root of your workspace, `ros2_ws`, and build your new package:

> [41] 打开一个控制台并进入你的工作空间根目录 `ros2_ws`，然后构建你的新包：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build --packages-select python_parameters
```

> **说明：** 重新构建 `python_parameters` 包以使新增的启动文件生效。

[42] Then source the setup files in a new terminal:

> [42] 然后在一个新终端中加载环境设置文件：

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/setup.bash
```

> **说明：** 在新终端中加载工作空间的 `setup.bash` 环境设置文件。

[43] Now run the node using the launch file we have just created:

> [43] 现在使用我们刚刚创建的启动文件来运行该节点：

```console
$ ros2 launch python_parameters python_parameters_launch.py
[INFO] [custom_minimal_param_node]: Hello earth!
```

> **说明：** 通过启动文件运行节点，验证首次日志输出已使用覆盖后的 `earth` 值。

[44] Further outputs should show `[INFO] [minimal_param_node]: Hello world!` every second.

> [44] 后续输出应该每秒显示一次 `[INFO] [minimal_param_node]: Hello world!`。

### 3.4 Summary

[45] You created a node with a custom parameter that can be set either from a launch file or the command line. You added the dependencies, executables, and a launch file to the package configuration files so that you could build and run them, and see the parameter in action.

> [45] 你创建了一个带有自定义参数的节点，该参数既可以通过启动文件设置，也可以通过命令行设置。你将依赖、可执行文件和启动文件添加到了包配置文件中，以便能够构建并运行它们，从而看到参数的实际效果。

### 3.5 Next steps

[46] Now that you have some packages and ROS 2 systems of your own, the next tutorial will show you how to examine issues in your environment and systems in case you have problems.

> [46] 既然你已经有了一些自己的包和 ROS 2 系统，下一个教程将向你展示在遇到问题时如何排查环境和系统中的故障。## 4. Understanding ROS 2 parameters

## 4. Understanding ROS 2 parameters

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Parameters/Understanding-ROS2-Parameters.html

[1] **Goal:** Learn how to get, set, save and reload parameters in ROS 2.

> [1] **目标：** 学习如何在 ROS 2 中获取、设置、保存和重新加载参数。

[2] **Tutorial level:** Beginner

> [2] **教程难度：** 初级

[3] **Time:** 5 minutes

> [3] **耗时：** 5 分钟

### 4.1 Background

[4] A parameter is a configuration value of a node. You can think of parameters as node settings. A node can store parameters as integers, floats, booleans, strings, and lists.

> [4] 参数是节点的配置值。你可以把参数理解为节点设置。节点可以将参数存储为整数、浮点数、布尔值、字符串和列表。

[5] In ROS 2, each node maintains its own parameters. For more background on parameters, please see the concept document.

> [5] 在 ROS 2 中，每个节点都维护着自己的参数。有关参数的更多背景知识，请参阅概念文档。

### 4.2 Prerequisites

[6] This tutorial uses the turtlesim package.

[7] As always, don't forget to source ROS 2 in every new terminal you open.

> [6] 本教程使用 turtlesim 包。
>
> [7] 一如既往，别忘了在你打开的每一个新终端中加载 ROS 2 环境。

### 4.3 Tasks

#### 4.3.1 Setup

[8] Start up the two turtlesim nodes, `/turtlesim` and `/teleop_turtle`.

> [8] 启动两个 turtlesim 节点，`/turtlesim` 和 `/teleop_turtle`。

[9] Open a new terminal and run:

> [9] 打开一个新终端并运行：

```console
$ ros2 run turtlesim turtlesim_node
```

> **说明：** 启动 `turtlesim` 包中的 `turtlesim_node` 仿真节点。

[10] Open another terminal and run:

> [10] 打开另一个终端并运行：

```console
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动键盘遥控节点 `turtle_teleop_key` 用于控制海龟。

#### 4.3.2 ros2 param list

[11] To see the parameters belonging to your nodes, open a new terminal and enter the command:

> [11] 要查看属于你节点的参数，打开一个新终端并输入命令：

```console
$ ros2 param list
/teleop_turtle:
  qos_overrides./parameter_events.publisher.depth
  qos_overrides./parameter_events.publisher.durability
  qos_overrides./parameter_events.publisher.history
  qos_overrides./parameter_events.publisher.reliability
  scale_angular
  scale_linear
  use_sim_time
/turtlesim:
  background_b
  background_g
  background_r
  qos_overrides./parameter_events.publisher.depth
  qos_overrides./parameter_events.publisher.durability
  qos_overrides./parameter_events.publisher.history
  qos_overrides./parameter_events.publisher.reliability
  use_sim_time
```

> **说明：** 列出当前活跃节点 `/teleop_turtle` 和 `/turtlesim` 的全部参数名称。

[12] You see the node namespaces, `/teleop_turtle` and `/turtlesim`, followed by each node's parameters.

> [12] 你会看到节点命名空间 `/teleop_turtle` 和 `/turtlesim`，后面跟着各自节点的参数。

[13] Every node has the parameter `use_sim_time`; it's not unique to turtlesim.

> [13] 每个节点都有参数 `use_sim_time`；它并不是 turtlesim 独有的。

[14] Based on their names, it looks like `/turtlesim`'s parameters determine the background color of the turtlesim window using RGB color values.

> [14] 根据它们的名称，看起来 `/turtlesim` 的参数使用 RGB 颜色值来决定 turtlesim 窗口的背景颜色。

[15] To determine a parameter's type, you can use `ros2 param get`.

> [15] 要确定某个参数的类型，可以使用 `ros2 param get`。

#### 4.3.3 ros2 param get

[16] To display the type and current value of a parameter, use the command:

> [16] 要显示某个参数的类型和当前值，使用命令：

```console
$ ros2 param get <node_name> <parameter_name>
```

> **说明：** 展示使用 `ros2 param get` 查询指定节点参数类型与当前值的语法。

[17] Let's find out the current value of `/turtlesim`'s parameter `background_g`:

> [17] 让我们查一下 `/turtlesim` 的参数 `background_g` 的当前值：

```console
$ ros2 param get /turtlesim background_g
Integer value is: 86
```

> **说明：** 查询 `/turtlesim` 节点的 `background_g` 参数，返回整型值 86。

[18] Now you know `background_g` holds an integer value.

> [18] 现在你知道 `background_g` 保存的是一个整数值。

[19] If you run the same command on `background_r` and `background_b`, you will get the values `69` and `255`, respectively.

> [19] 如果你对 `background_r` 和 `background_b` 运行相同的命令，将分别得到值 `69` 和 `255`。

#### 4.3.4 ros2 param set

[20] To change a parameter's value at runtime, use the command:

> [20] 要在运行时更改参数的值，使用命令：

```console
$ ros2 param set <node_name> <parameter_name> <value>
```

> **说明：** 展示使用 `ros2 param set` 在运行时修改节点参数值的命令语法。

[21] Let's change `/turtlesim`'s background color:

> [21] 让我们更改 `/turtlesim` 的背景颜色：

```console
$ ros2 param set /turtlesim background_r 150
Set parameter successful
```

> **说明：** 将 `/turtlesim` 的 `background_r` 设为 150 并验证设置成功。

[22] The background of your turtlesim window should change colors:

> [22] 你的 turtlesim 窗口背景应该会改变颜色：

> 〔原文此处有图：images/set.png〕

[23] Setting parameters with the `set` command will only change them in your current session, not permanently. However, you can save your settings and reload them the next time you start a node.

> [23] 使用 `set` 命令设置参数只会在当前会话中生效，而不是永久性的。不过，你可以保存你的设置，并在下次启动节点时重新加载它们。

#### 4.3.5 ros2 param dump

[24] You can view all of a node's current parameter values by using the command:

> [24] 你可以使用以下命令查看某个节点当前的所有参数值：

```console
$ ros2 param dump <node_name>
```

> **说明：** 展示使用 `ros2 param dump` 导出指定节点全部当前参数的语法。

[25] The command prints to the standard output (stdout) by default but you can also redirect the parameter values into a file to save them for later. To save your current configuration of `/turtlesim`'s parameters into the file `turtlesim.yaml`, enter the command:

> [25] 该命令默认打印到标准输出（stdout），但你也可以将参数值重定向到文件中保存以备后用。要将 `/turtlesim` 当前的参数配置保存到文件 `turtlesim.yaml` 中，输入命令：

```console
$ ros2 param dump /turtlesim > turtlesim.yaml
```

> **说明：** 将 `/turtlesim` 节点当前所有参数重定向保存到 `turtlesim.yaml` 文件。

[26] You will find a new file in the current working directory your shell is running in. If you open this file, you'll see the following content:

> [26] 你会在 shell 当前运行的工作目录中发现一个新文件。如果打开这个文件，你会看到以下内容：

```yaml
/turtlesim:
  ros__parameters:
    background_b: 255
    background_g: 86
    background_r: 150
    qos_overrides:
      /parameter_events:
        publisher:
          depth: 1000
          durability: volatile
          history: keep_last
          reliability: reliable
    use_sim_time: false
```

> **说明：** 展示导出的 `turtlesim.yaml` 内容，包含背景 RGB、QoS 覆盖与仿真时间参数。

[27] Dumping parameters comes in handy if you want to reload the node with the same parameters in the future.

> [27] 如果你想在将来以相同的参数重新加载该节点，导出参数会非常方便。

#### 4.3.6 ros2 param load

[28] You can load parameters from a file to a currently running node using the command:

> [28] 你可以使用以下命令将文件中的参数加载到当前正在运行的节点中：

```console
$ ros2 param load <node_name> <parameter_file>
```

> **说明：** 展示使用 `ros2 param load` 从文件向运行中节点加载参数的语法。

[29] To load the `turtlesim.yaml` file generated with `ros2 param dump` into `/turtlesim` node's parameters, enter the command:

> [29] 要将用 `ros2 param dump` 生成的 `turtlesim.yaml` 文件加载到 `/turtlesim` 节点的参数中，输入命令：

```console
$ ros2 param load /turtlesim turtlesim.yaml
Set parameter background_b successful
Set parameter background_g successful
Set parameter background_r successful
Set parameter qos_overrides./parameter_events.publisher.depth failed: parameter 'qos_overrides./parameter_events.publisher.depth' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.durability failed: parameter 'qos_overrides./parameter_events.publisher.durability' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.history failed: parameter 'qos_overrides./parameter_events.publisher.history' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.reliability failed: parameter 'qos_overrides./parameter_events.publisher.reliability' cannot be set because it is read-only
Set parameter use_sim_time successful
```

> **说明：** 将 `turtlesim.yaml` 加载到 `/turtlesim`，可写参数成功而只读 QoS 参数报错。

**Note**

[30] Read-only parameters can only be modified at startup and not afterwards, that is why there are some warnings for the "qos_overrides" parameters.

> [30] 只读参数只能在启动时修改，之后不能修改，这就是为什么会出现一些针对“qos_overrides”参数的警告。

#### 4.3.7 Load parameter file on node startup

[31] To start the same node using your saved parameter values, use:

> [31] 要使用你保存的参数值启动同一个节点，请使用：

```console
$ ros2 run <package_name> <executable_name> --ros-args --params-file <file_name>
```

> **说明：** 展示启动节点时通过 `--params-file` 传入参数文件的通用命令语法。

[32] This is the same command you always use to start turtlesim, with the added flags `--ros-args` and `--params-file`, followed by the file you want to load.

> [32] 这与你平时启动 turtlesim 的命令相同，只是添加了 `--ros-args` 和 `--params-file` 标志，后面跟上你想要加载的文件。

[33] Stop your running turtlesim node, and try reloading it with your saved parameters, using:

> [33] 停止正在运行的 turtlesim 节点，然后尝试使用保存的参数重新加载它：

```console
$ ros2 run turtlesim turtlesim_node --ros-args --params-file turtlesim.yaml
```

> **说明：** 启动 `turtlesim_node` 并加载 `turtlesim.yaml` 以恢复保存的背景颜色配置。

[34] The turtlesim window should appear as usual, but with the purple background you set earlier.

> [34] turtlesim 窗口应该会像往常一样出现，但带有你之前设置的紫色背景。

**Note**

[35] When a parameter file is used at node startup, all parameters, including the read-only ones, will be updated.

> [35] 在节点启动时使用参数文件，所有参数（包括只读参数）都会被更新。

### 4.4 Summary

[36] Nodes have parameters to define their default configuration values. You can `get` and `set` parameter values from the command line. You can also save the parameter settings to a file to reload them in a future session.

> [36] 节点通过参数来定义其默认配置值。你可以从命令行 `get` 和 `set` 参数值。你还可以将参数设置保存到文件中，以便在以后的会话中重新加载。

### 4.5 Next steps

[37] Jumping back to ROS 2 communication methods, in the next tutorial you'll learn about actions.

> [37] 回到 ROS 2 的通信方式，在下一个教程中你将学习动作。## 5. Creating a launch file

## 5. Creating a launch file

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Creating-Launch-Files.html

[1] **Goal:** Create a launch file to run a complex ROS 2 system.

> [1] **目标：** 创建一个启动文件来运行一个复杂的 ROS 2 系统。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 10 minutes

> [3] **耗时：** 10 分钟

### 5.1 Prerequisites

[4] This tutorial uses the rqt_graph and turtlesim packages.

[5] You will also need to use a text editor of your preference.

[6] As always, don't forget to source ROS 2 in every new terminal you open.

> [4] 本教程使用 rqt_graph 和 turtlesim 包。
>
> [5] 你还需要使用一个你喜欢的文本编辑器。
>
> [6] 一如既往，别忘了在你打开的每一个新终端中加载 ROS 2 环境。

### 5.2 Background

[7] The launch system in ROS 2 is responsible for helping the user describe the configuration of their system and then execute it as described. The configuration of the system includes what programs to run, where to run them, what arguments to pass them, and ROS-specific conventions which make it easy to reuse components throughout the system by giving them each a different configuration.

> [7] ROS 2 中的启动系统负责帮助用户描述其系统的配置，然后按所描述的方式执行。系统的配置包括要运行哪些程序、在哪里运行它们、向它们传递什么参数，以及 ROS 特有的约定——这些约定通过为组件提供各自不同的配置，使它们易于在整个系统中复用。

[8] It is also responsible for monitoring the state of the processes launched, and reporting and/or reacting to changes in the state of those processes.

> [8] 它还负责监控所启动进程的状态，并报告和/或响应这些进程状态的变化。

[9] Launch files written in XML, YAML, or Python can start and stop different nodes as well as trigger and act on various events. See ../../../How-To-Guides/Launch-file-different-formats for a description of the different formats. The package providing this framework is `launch_ros`, which uses the non-ROS-specific `launch` framework underneath.

> [9] 用 XML、YAML 或 Python 编写的启动文件可以启动和停止不同的节点，还可以触发和响应各种事件。有关不同格式的说明，请参阅 ../../../How-To-Guides/Launch-file-different-formats。提供此框架的包是 `launch_ros`，它在底层使用了非 ROS 专用的 `launch` 框架。

[10] The design document（https://design.ros2.org/articles/roslaunch.html） details the goal of the design of ROS 2's launch system (not all functionality is currently available).

> [10] 设计文档（https://design.ros2.org/articles/roslaunch.html）详细说明了 ROS 2 启动系统的设计目标（目前并非所有功能都已可用）。

### 5.3 Tasks

#### 5.3.1 Setup

[11] Create a new directory to store your launch files:

> [11] 创建一个新目录来存放你的启动文件：

```console
$ mkdir launch
```

> **说明：** 创建用于存放启动文件的 `launch` 目录。

#### 5.3.2 Write the launch file

[12] Let's put together a ROS 2 launch file using the `turtlesim` package and its executables. As mentioned above, this can either be in XML, YAML, or Python.

> [12] 让我们使用 `turtlesim` 包及其可执行文件组装一个 ROS 2 启动文件。如前所述，这可以用 XML、YAML 或 Python 来编写。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[13] Copy and paste the complete code into the `launch/turtlesim_mimic_launch.py` file:

> [13] 将完整代码复制并粘贴到 `launch/turtlesim_mimic_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            namespace='turtlesim1',
            executable='turtlesim_node',
            name='sim',
            arguments=['--ros-args', '--log-level', 'info']
        ),
        Node(
            package='turtlesim',
            namespace='turtlesim2',
            executable='turtlesim_node',
            name='sim',
            ros_arguments=['--log-level', 'warn']
        ),
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtlesim1/turtle1/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
    ])
```

> **说明：** 编写启动文件同时启动两个不同命名空间的仿真节点和一个重映射的 `mimic` 节点。

##### 5.3.2.1 Examine the launch file

[14] All of the launch files above are launching a system of three nodes, all from the `turtlesim` package. The goal of the system is to launch two turtlesim windows, and have one turtle mimic the movements of the other.

> [14] 上述所有启动文件都在启动一个由三个节点组成的系统，这些节点都来自 `turtlesim` 包。该系统的目标是启动两个 turtlesim 窗口，并让一只海龟模仿另一只海龟的运动。

[15] When launching the two turtlesim nodes, the primary difference between them is their namespace values. Unique namespaces allow the system to start two nodes without node name or topic name conflicts. Both turtles in this system receive commands over the same topic and publish their pose over the same topic. With unique namespaces, messages meant for different turtles can be distinguished.

> [15] 启动这两个 turtlesim 节点时，它们之间的主要区别是各自的命名空间值。唯一的命名空间使系统能够启动两个节点而不会发生节点名或话题名冲突。该系统中的两只海龟通过相同的话题接收命令，并通过相同的话题发布它们的位姿。有了唯一的命名空间，发给不同海龟的消息就可以区分开来。

[16] The two turtlesim nodes also demonstrate different ways to pass arguments to nodes. The first node uses `args` to pass arguments directly to the executable, requiring the `--ros-args` flag for ROS-specific arguments. The second node uses `ros_args` (`ros_arguments` in Python), designed specifically for ROS arguments.

> [16] 这两个 turtlesim 节点还演示了向节点传递参数的不同方式。第一个节点使用 `args` 将参数直接传递给可执行文件，对于 ROS 专用参数需要使用 `--ros-args` 标志。第二个节点使用 `ros_args`（在 Python 中为 `ros_arguments`），它专为 ROS 参数设计。

[17] Use `args` when mixing ROS and non-ROS arguments (e.g., `my_custom_arg --ros-args --log-level info`), or `ros_args` for cleaner syntax with only ROS arguments like remappings, parameters, or log levels.

> [17] 在混合使用 ROS 参数和非 ROS 参数时（例如 `my_custom_arg --ros-args --log-level info`）使用 `args`，或者在仅使用重映射、参数或日志级别等 ROS 参数时使用 `ros_args` 以获得更简洁的语法。

[18] The final node is also from the `turtlesim` package, but a different executable: `mimic`. This node has added configuration details in the form of remappings. `mimic`'s `/input/pose` topic is remapped to `/turtlesim1/turtle1/pose` and it's `/output/cmd_vel` topic to `/turtlesim2/turtle1/cmd_vel`. This means `mimic` will subscribe to `/turtlesim1/sim`'s pose topic and republish it for `/turtlesim2/sim`'s velocity command topic to subscribe to. In other words, `turtlesim2` will mimic `turtlesim1`'s movements.

> [18] 最后一个节点同样来自 `turtlesim` 包，但属于不同的可执行文件：`mimic`。该节点以重映射的形式添加了配置细节。`mimic` 的 `/input/pose` 话题被重映射到 `/turtlesim1/turtle1/pose`，而它的 `/output/cmd_vel` 话题被重映射到 `/turtlesim2/turtle1/cmd_vel`。这意味着 `mimic` 将订阅 `/turtlesim1/sim` 的位姿话题，并将其重新发布以供 `/turtlesim2/sim` 的速度命令话题订阅。换句话说，`turtlesim2` 将模仿 `turtlesim1` 的运动。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[19] These import statements pull in some Python `launch` modules.

> [19] 这些 import 语句引入了一些 Python `launch` 模块。

```python
from launch import LaunchDescription
from launch_ros.actions import Node
```

> **说明：** 导入构建 ROS 2 Python 启动文件所需的 `LaunchDescription` 和 `Node` 类。

[20] Next, the launch description itself begins:

> [20] 接下来，启动描述本身开始了：

```python
def generate_launch_description():
    return LaunchDescription([
    ])
```

> **说明：** 定义返回 `LaunchDescription` 列表的标准启动入口函数框架。

[21] The first two actions in the launch description launch the two turtlesim windows with different argument passing approaches:

> [21] 启动描述中的前两个动作以不同的参数传递方式启动两个 turtlesim 窗口：

```python
        Node(
            package='turtlesim',
            namespace='turtlesim1',
            executable='turtlesim_node',
            name='sim',
            arguments=['--ros-args', '--log-level', 'info']
        ),
        Node(
            package='turtlesim',
            namespace='turtlesim2',
            executable='turtlesim_node',
            name='sim',
            ros_arguments=['--log-level', 'warn']
        ),
```

> **说明：** 分别用 `arguments` 和 `ros_arguments` 配置并启动两个带独立命名空间的仿真节点。

[22] The final action launches the mimic node with the remaps:

> [22] 最后一个动作启动带有重映射配置的 mimic 节点：

```python
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtlesim1/turtle1/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
```

> **说明：** 启动 `mimic` 节点并将其输入位姿与输出速度话题重映射到两只海龟。

#### 5.3.3 ros2 launch

[23] To run the launch file created above, enter into the directory you created earlier and run the following command:

> [23] 要运行上面创建的启动文件，进入你之前创建的目录并运行以下命令：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```console
$ cd launch
$ ros2 launch turtlesim_mimic_launch.py
```

> **说明：** 进入 `launch` 目录并通过 `ros2 launch` 直接运行 `turtlesim_mimic_launch.py`。

**Note**

[24] It is possible to launch a launch file directly (as we do above), or provided by a package. When it is provided by a package, the syntax is:

> [24] 既可以直接启动一个启动文件（正如我们上面所做的），也可以启动由包提供的启动文件。当它由包提供时，语法为：

```console
$ ros2 launch <package_name> <launch_file_name>
```

> **说明：** 展示使用 `ros2 launch` 启动指定包内启动文件的标准命令语法。

[25] You learned about creating packages in ../../Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.

> [25] 你在 ../../Beginner-Client-Libraries/Creating-Your-First-ROS2-Package 中学习了如何创建包。

**Note**

[26] For packages with launch files, it is a good idea to add an `exec_depend` dependency on the `ros2launch` package in your package's `package.xml`:

> [26] 对于包含启动文件的包，最好在包的 `package.xml` 中添加对 `ros2launch` 包的 `exec_depend` 依赖：

```xml
<exec_depend>ros2launch</exec_depend>
```

> **说明：** 在 `package.xml` 中添加对 `ros2launch` 的运行时执行依赖声明。

[27] This helps make sure that the `ros2 launch` command is available after building your package. It also ensures that all launch file formats are recognized.

> [27] 这有助于确保在构建你的包之后 `ros2 launch` 命令可用。它还确保所有启动文件格式都能被识别。

[28] Two turtlesim windows will open, and you will see the following `[INFO]` messages telling you which nodes your launch file has started:

> [28] 两个 turtlesim 窗口将会打开，你会看到以下 `[INFO]` 消息，告诉你启动文件启动了哪些节点：

```console
[INFO] [launch]: Default logging verbosity is set to INFO
[INFO] [turtlesim_node-1]: process started with pid [11714]
[INFO] [turtlesim_node-2]: process started with pid [11715]
[INFO] [mimic-3]: process started with pid [11716]
```

> **说明：** 显示启动文件成功拉起三个节点进程及其 PID 的日志输出。

[29] To see the system in action, open a new terminal and run the `ros2 topic pub` command on the `/turtlesim1/turtle1/cmd_vel` topic to get the first turtle moving:

> [29] 要查看系统的实际运行效果，打开一个新终端并在 `/turtlesim1/turtle1/cmd_vel` 话题上运行 `ros2 topic pub` 命令，让第一只海龟动起来：

```console
$ ros2 topic pub -r 1 /turtlesim1/turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -1.8}}"
```

> **说明：** 以 1Hz 频率向第一只海龟发布线速度和角速度指令使其画圆移动。

[30] You will see both turtles following the same path.

> [30] 你会看到两只海龟沿着相同的路径移动。

> 〔原文此处有图：images/mimic.png〕

#### 5.3.4 Introspect the system with rqt_graph

[31] While the system is still running, open a new terminal and run `rqt_graph` to get a better idea of the relationship between the nodes in your launch file.

> [31] 当系统仍在运行时，打开一个新终端并运行 `rqt_graph`，以便更清楚地了解启动文件中各节点之间的关系。

[32] Run the command:

> [32] 运行命令：

```console
$ ros2 run rqt_graph rqt_graph
```

> **说明：** 启动 `rqt_graph` 可视化工具以检查当前节点与话题的订阅发布关系。

> 〔原文此处有图：images/mimic_graph.png〕

[33] A hidden node (the `ros2 topic pub` command you ran) is publishing data to the `/turtlesim1/turtle1/cmd_vel` topic on the left, which the `/turtlesim1/sim` node is subscribed to. The rest of the graph shows what was described earlier: `mimic` is subscribed to `/turtlesim1/sim`'s pose topic, and publishes to `/turtlesim2/sim`'s velocity command topic.

> [33] 一个隐藏节点（你运行的 `ros2 topic pub` 命令）正在左侧向 `/turtlesim1/turtle1/cmd_vel` 话题发布数据，`/turtlesim1/sim` 节点订阅了该话题。图的其余部分展示了之前描述的关系：`mimic` 订阅 `/turtlesim1/sim` 的位姿话题，并发布到 `/turtlesim2/sim` 的速度命令话题。

### 5.4 Summary

[34] Launch files simplify running complex systems with many nodes and specific configuration details. You can create launch files using XML, YAML, or Python, and run them using the `ros2 launch` command.

> [34] 启动文件简化了包含众多节点和特定配置细节的复杂系统的运行。你可以使用 XML、YAML 或 Python 创建启动文件，并使用 `ros2 launch` 命令运行它们。## 6. Using ROS 2 launch for large projects

## 6. Using ROS 2 launch for large projects

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Using-ROS2-Launch-For-Large-Projects.html

[1] **Goal:** Learn best practices of managing large projects using ROS 2 launch files.

> [1] **目标：** 学习使用 ROS 2 启动文件管理大型项目的最佳实践。

[2] **Tutorial level:** Intermediate

> [2] **教程难度：** 中级

[3] **Time:** 20 minutes

> [3] **耗时：** 20 分钟

### 6.1 Background

[4] This tutorial describes some tips for writing launch files for large projects. The focus is on how to structure launch files so they may be reused as much as possible in different situations. Additionally, it covers usage examples of different ROS 2 launch tools, like parameters, YAML files, remappings, namespaces, default arguments, and RViz configs.

> [4] 本教程介绍为大型项目编写启动文件的一些技巧。重点是如何组织启动文件的结构，使其在不同场景下尽可能可复用。此外，还涵盖了不同 ROS 2 启动工具的使用示例，如参数、YAML 文件、重映射、命名空间、默认参数和 RViz 配置。

### 6.2 Prerequisites

[5] This tutorial uses the turtlesim and turtle_tf2_py packages. This tutorial also assumes you have created a new package of build type `ament_python` called `launch_tutorial`.

> [5] 本教程使用 turtlesim 和 turtle_tf2_py 包。本教程还假设你已经创建了一个名为 `launch_tutorial`、构建类型为 `ament_python` 的新包。

### 6.3 Introduction

[6] Large applications on a robot typically involve several interconnected nodes, each of which can have many parameters. Simulation of multiple turtles in the turtle simulator can serve as a good example. The turtle simulation consists of multiple turtle nodes, the world configuration, and the TF broadcaster and listener nodes.

> [6] 机器人上的大型应用通常涉及多个相互连接的节点，每个节点都可能有许多参数。在海龟仿真器中仿真多只海龟就是一个很好的例子。海龟仿真由多个海龟节点、世界配置以及 TF 广播器和监听器节点组成。

[7] Between all of the nodes, there are a large number of ROS parameters that affect the behavior and appearance of these nodes. ROS 2 launch files allow us to start all nodes and set corresponding parameters in one place. By the end of a tutorial, you will build the `launch_turtlesim_launch` launch file in the `launch_tutorial` package.

> [7] 在所有节点之间，存在大量影响这些节点行为和外观的 ROS 参数。ROS 2 启动文件允许我们在一个地方启动所有节点并设置相应的参数。到本教程结束时，你将在 `launch_tutorial` 包中构建 `launch_turtlesim_launch` 启动文件。

[8] This launch file will bring up different nodes responsible for the simulation of two turtlesim simulations, starting TF broadcasters and listener, loading parameters, and launching an RViz configuration. In this tutorial, we'll go over this launch file and all related features used.

> [8] 该启动文件将启动负责运行两个 turtlesim 仿真、启动 TF 广播器和监听器、加载参数以及启动 RViz 配置的各个节点。在本教程中，我们将逐一讲解这个启动文件及其用到的所有相关特性。

**Attention**

[9] Launch files can be written in XML, YAML, or Python format.

> [9] 启动文件可以用 XML、YAML 或 Python 格式编写。

[10] Throughout this tutorial, launch files are shown in all three formats using tabs. You can choose whichever format you prefer - they are functionally equivalent. Wherever you see the file name `launch_turtlesim_launch` make sure to use the correct file extension for your launch file type (i.e. `launch_turtlesim_launch.py` for Python, `launch_turtlesim_launch.xml` for XML, and `launch_turtlesim_launch.yaml` for YAML.

> [10] 在整个教程中，启动文件通过标签页以全部三种格式展示。你可以选择自己喜欢的任意一种格式——它们在功能上是等价的。凡是看到文件名 `launch_turtlesim_launch` 的地方，请确保为你的启动文件类型使用正确的文件扩展名（即 Python 用 `launch_turtlesim_launch.py`，XML 用 `launch_turtlesim_launch.xml`，YAML 用 `launch_turtlesim_launch.yaml`）。

### 6.4 Writing launch files

#### 6.4.1 Top-level organization

[11] One of the aims in the process of writing launch files should be making them as reusable as possible. This could be done by clustering related nodes and configurations into separate launch files. Afterwards, a top-level launch file dedicated to a specific configuration could be written.

> [11] 编写启动文件过程中的目标之一应该是使其尽可能可复用。这可以通过将相关的节点和配置归类到独立的启动文件中来实现。之后，可以编写一个专门针对特定配置的顶层启动文件。

[12] This would allow moving between identical robots to be done without changing the launch files at all. Even a change such as moving from a real robot to a simulated one can be done with only a few changes.

> [12] 这将允许在相同机器人之间切换时完全无需修改启动文件。即使是像从真实机器人切换到仿真机器人这样的变更，也只需很少的改动即可完成。

[13] We will now go over the top-level launch file structure that makes this possible. Firstly, we will create a launch file that will call separate launch files. To do this, let's create a `launch_turtlesim_launch` file in the `/launch` folder of our `launch_tutorial` package.

> [13] 现在我们将讲解实现这一点的顶层启动文件结构。首先，我们将创建一个用于调用各个独立启动文件的启动文件。为此，我们在 `launch_tutorial` 包的 `/launch` 文件夹中创建一个 `launch_turtlesim_launch` 文件。

**Attention**

[14] Earlier launch system versions may not support `let` inside `include` statements and require `arg` instead. The syntax is the same: `name` and `value` attributes remain unchanged (e.g., `arg name="target_frame" value="carrot1" /`).

> [14] 较早版本的启动系统可能不支持在 `include` 语句内使用 `let`，而需要改用 `arg`。语法是相同的：`name` 和 `value` 属性保持不变（例如 `arg name="target_frame" value="carrot1" /`）。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[15] Copy and paste the complete code into the `launch/launch_turtlesim_launch.py` file:

> [15] 将完整代码复制并粘贴到 `launch/launch_turtlesim_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    launch_dir = PathJoinSubstitution([FindPackageShare('launch_tutorial'), 'launch'])
    return LaunchDescription([
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_world_1_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_world_2_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'broadcaster_listener_launch.py']),
            launch_arguments={'target_frame': 'carrot1'}.items()
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'mimic_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'fixed_broadcaster_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_rviz_launch.py'])
        ),
    ])
```

> **说明：** 编写顶层启动文件，按路径依次包含六个子组件启动文件并传入目标坐标系参数。

[16] This launch file includes a set of other launch files. Each of these included launch files contains nodes, parameters, and possibly, nested includes, which pertain to one part of the system. To be exact, we launch two turtlesim simulation worlds, TF broadcaster, TF listener, mimic, fixed frame broadcaster, and RViz nodes.

> [16] 此启动文件包含了一组其他启动文件。这些被包含的启动文件各自包含节点、参数，可能还有嵌套的 include，分别对应系统的某一部分。确切地说，我们启动了两个 turtlesim 仿真世界、TF 广播器、TF 监听器、mimic、固定坐标系广播器和 RViz 节点。

**Note**

[17] Design Tip: Top-level launch files should be short, consist of includes to other files corresponding to subcomponents of the application, and commonly changed parameters.

> [17] 设计提示：顶层启动文件应该简短，由指向应用各子组件对应文件的 include 以及常用可调参数组成。

[18] Writing launch files in the following manner makes it easy to swap out one piece of the system, as we'll see later. However, there are cases when some nodes or launch files have to be launched separately due to performance and usage reasons.

> [18] 以这种方式编写启动文件可以轻松替换系统的某一部分，我们稍后会看到这一点。不过，在某些情况下，出于性能和使用原因，某些节点或启动文件必须单独启动。

**Note**

[19] Design tip: Be aware of the tradeoffs when deciding how many top-level launch files your application requires.

> [19] 设计提示：在决定你的应用需要多少个顶层启动文件时，请注意其中的权衡。

#### 6.4.2 Parameters

##### 6.4.2.1 Setting parameters in the launch file

[20] We will begin by writing a launch file that will start our first turtlesim simulation. First, create a new file called `turtlesim_world_1_launch`.

> [20] 我们将从编写启动第一个 turtlesim 仿真的启动文件开始。首先，创建一个名为 `turtlesim_world_1_launch` 的新文件。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[21] Copy and paste the complete code into the `launch/turtlesim_world_1_launch.py` file:

> [21] 将完整代码复制并粘贴到 `launch/turtlesim_world_1_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('background_r', default_value='0'),
        DeclareLaunchArgument('background_g', default_value='84'),
        DeclareLaunchArgument('background_b', default_value='122'),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            parameters=[{
                'background_r': LaunchConfiguration('background_r'),
                'background_g': LaunchConfiguration('background_g'),
                'background_b': LaunchConfiguration('background_b'),
            }]
        ),
    ])
```

> **说明：** 声明默认 RGB 启动参数，并将其传给 `turtlesim_node` 启动第一个仿真世界。

[22] This launch file starts the `turtlesim_node` node, which starts the turtlesim simulation, with simulation configuration parameters that are defined and passed to the nodes.

> [22] 该启动文件会启动 `turtlesim_node` 节点（从而启动 turtlesim 仿真），并将定义好的仿真配置参数传递给节点。

##### 6.4.2.2 Loading parameters from YAML file

[23] In the second launch, we will start a second turtlesim simulation with a different configuration. Now create a `turtlesim_world_2_launch` file.

> [23] 在第二个启动文件中，我们将以不同的配置启动第二个 turtlesim 仿真。现在创建一个 `turtlesim_world_2_launch` 文件。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[24] Copy and paste the complete code into the `launch/turtlesim_world_2_launch.py` file:

> [24] 将完整代码复制并粘贴到 `launch/turtlesim_world_2_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='turtlesim2',
            name='sim',
            parameters=[PathJoinSubstitution([
                FindPackageShare('launch_tutorial'), 'config', 'turtlesim.yaml'])
            ],
        ),
    ])
```

> **说明：** 在 `turtlesim2` 命名空间启动第二个仿真节点，并从包内 YAML 文件加载参数。

[25] This launch file will launch the same `turtlesim_node` with parameter values that are loaded directly from the YAML configuration file. Defining arguments and parameters in YAML files make it easy to store and load a large number of variables. It is also worth noting that this YAML file is not another launch file, it is a configuration file for the `turtlesim_node` that sets parameters for the node.

> [25] 该启动文件将启动同一个 `turtlesim_node`，其参数值直接从 YAML 配置文件加载。在 YAML 文件中定义参数使存储和加载大量变量变得容易。同样值得注意的是，这个 YAML 文件并不是另一个启动文件，而是 `turtlesim_node` 的配置文件，用于为该节点设置参数。

[26] In addition, YAML files can be easily exported from the current `ros2 param` list. To learn how to do that, refer to the Understand parameters tutorial.

> [26] 此外，YAML 文件可以轻松地从当前的 `ros2 param` 列表导出。要了解如何操作，请参阅理解参数教程。

[27] Let's now create a configuration file, `turtlesim.yaml`, in the `/config` folder of our package, which will be loaded by our launch file.

> [27] 现在让我们在包的 `/config` 文件夹中创建一个配置文件 `turtlesim.yaml`，它将由我们的启动文件加载。

```yaml
/turtlesim2/sim:
   ros__parameters:
      background_b: 255
      background_g: 86
      background_r: 150
```

> **说明：** 在 `turtlesim.yaml` 中为 `/turtlesim2/sim` 节点显式指定背景 RGB 参数值。

[28] To learn more about using parameters and using YAML files, take a look at the Understand parameters tutorial.

> [28] 要了解更多关于使用参数和使用 YAML 文件的知识，请查看理解参数教程。

##### 6.4.2.3 Using wildcards in YAML files

[29] There are cases when we want to set the same parameters in more than one node. These nodes could have different namespaces or names but still have the same parameters. Defining separate YAML files that explicitly define namespaces and node names is not efficient.

> [29] 有些情况下，我们希望在多个节点中设置相同的参数。这些节点可能有不同的命名空间或名称，但仍然具有相同的参数。为显式指定命名空间和节点名而编写单独的 YAML 文件效率不高。

[30] A solution is to use wildcard characters, which act as substitutions for unknown characters in a text value, to apply parameters to several different nodes.

> [30] 一种解决方案是使用通配符（在文本值中作为未知字符的替代符），将参数应用到多个不同的节点。

[31] Now let's create a new `turtlesim_world_3_launch` file similar to `turtlesim_world_2_launch` to include one more `turtlesim_node` node in a new namespace `turtlesim3`:

> [31] 现在让我们创建一个与 `turtlesim_world_2_launch` 类似的新文件 `turtlesim_world_3_launch`，以在新的命名空间 `turtlesim3` 中再包含一个 `turtlesim_node` 节点：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[32] Copy and paste the complete code into the `launch/turtlesim_world_3_launch.py` file:

> [32] 将完整代码复制并粘贴到 `launch/turtlesim_world_3_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='turtlesim3',
            name='sim',
            parameters=[
                PathJoinSubstitution([
                    FindPackageShare('launch_tutorial'), 'config', 'turtlesim.yaml']),
            ],
        ),
    ])
```

> **说明：** 在 `turtlesim3` 命名空间启动第三个仿真节点并尝试加载同一个 YAML 配置文件。

[33] Loading the same YAML file, however, will not affect the appearance of the third turtlesim world. The reason is that its parameters are stored under another namespace as shown below:

> [33] 然而，加载同一个 YAML 文件并不会影响第三个 turtlesim 世界的外观。原因是它的参数存储在另一个命名空间下，如下所示：

```console
/turtlesim3/sim:
   background_b
   background_g
   background_r
```

> **说明：** 展示第三个仿真节点因处于 `/turtlesim3/sim` 命名空间而使用的独立参数路径。

[34] Therefore, instead of creating a new configuration for the same node that use the same parameters, we can use wildcards syntax. `/**` will assign all the parameters in every node, despite differences in node names and namespaces.

> [34] 因此，与其为使用相同参数的同一节点创建新配置，我们可以使用通配符语法。`/**` 会将所有参数分配给每一个节点，无论节点名称和命名空间有何不同。

[35] We will now update the `turtlesim.yaml`, in the `/config` folder in the following manner:

> [35] 我们现在按如下方式更新 `/config` 文件夹中的 `turtlesim.yaml`：

```yaml
/**:
   ros__parameters:
      background_b: 255
      background_g: 86
      background_r: 150
```

> **说明：** 在 `turtlesim.yaml` 中改用 `/**` 通配符使背景颜色参数对所有节点生效。

[36] Now include the `turtlesim_world_3_launch` launch description in our main launch file. Using that configuration file in our launch descriptions will assign `background_b`, `background_g`, and `background_r` parameters to specified values in `turtlesim3/sim` and `turtlesim2/sim` nodes.

> [36] 现在将 `turtlesim_world_3_launch` 启动描述包含到我们的主启动文件中。在我们的启动描述中使用该配置文件，会将 `turtlesim3/sim` 和 `turtlesim2/sim` 节点中的 `background_b`、`background_g` 和 `background_r` 参数设置为指定值。

#### 6.4.3 Namespaces

[37] As you may have noticed, we have defined the namespace for the turtlesim world in the `turtlesim_world_2_launch` file. Unique namespaces allow the system to start two similar nodes without node name or topic name conflicts.

> [37] 你可能已经注意到，我们在 `turtlesim_world_2_launch` 文件中为 turtlesim 世界定义了命名空间。唯一的命名空间允许系统启动两个相似的节点，而不会发生节点名或话题名冲突。

```python
namespace='turtlesim2',
```

> **说明：** 展示在单个节点定义中通过 `namespace` 参数指定 `turtlesim2` 命名空间的写法。

[38] However, if the launch file contains a large number of nodes, defining namespaces for each of them can become tedious. To solve that issue, the `PushROSNamespace` action can be used to define the global namespace for each launch file description. Every nested node will inherit that namespace automatically.

> [38] 但是，如果启动文件包含大量节点，为每个节点逐一定义命名空间就会变得繁琐。为了解决这个问题，可以使用 `PushROSNamespace` 动作来为每个启动文件描述定义全局命名空间。每个嵌套节点都会自动继承该命名空间。

**Attention**

[39] `PushROSNamespace` has to be the first action in the list for the following actions to apply the namespace.

> [39] `PushROSNamespace` 必须是列表中的第一个动作，后续动作才能应用该命名空间。

[40] To do that, firstly, we need to remove the `namespace='turtlesim2'` line from the `turtlesim_world_2_launch` file. Afterwards, we need to update the `launch_turtlesim_launch` to change the include statement to the following:

> [40] 为此，首先我们需要从 `turtlesim_world_2_launch` 文件中删除 `namespace='turtlesim2'` 这一行。之后，我们需要更新 `launch_turtlesim_launch`，将 include 语句修改如下：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```python
from launch.actions import GroupAction
from launch_ros.actions import PushROSNamespace

   ...
   GroupAction(
     actions=[
         PushROSNamespace('turtlesim2'),
         IncludeLaunchDescription(PathJoinSubstitution([launch_dir, 'turtlesim_world_2_launch.py'])),
      ]
   ),
```

> **说明：** 使用 `GroupAction` 与 `PushROSNamespace` 为被包含启动文件中的所有节点统一推送命名空间。

[41] As a result, each node in the `turtlesim_world_2_launch` launch description will have a `turtlesim2` namespace.

> [41] 结果，`turtlesim_world_2_launch` 启动描述中的每个节点都将拥有 `turtlesim2` 命名空间。

#### 6.4.4 Reusing nodes

[42] Now create a `broadcaster_listener_launch` file.

> [42] 现在创建一个 `broadcaster_listener_launch` 文件。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[43] Copy and paste the complete code into the `launch/broadcaster_listener_launch.py` file:

> [43] 将完整代码复制并粘贴到 `launch/broadcaster_listener_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'target_frame', default_value='turtle1',
            description='Target frame name.',
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster1',
            parameters=[
                {'turtlename': 'turtle1'}
            ],
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster2',
            parameters=[
                {'turtlename': 'turtle2'}
            ],
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_listener',
            name='listener',
            parameters=[
                {'target_frame': LaunchConfiguration('target_frame')}
            ],
        ),
    ])
```

> **说明：** 声明 `target_frame` 参数，复用广播器节点两次，并启动监听目标坐标系的监听器节点。

[44] In this file, we have declared the `target_frame` launch argument with a default value of `turtle1`. The default value means that the launch file can receive an argument to forward to its nodes, or in case the argument is not provided, it will pass the default value to its nodes.

> [44] 在这个文件中，我们声明了默认值为 `turtle1` 的 `target_frame` 启动参数。默认值意味着启动文件既可以接收一个参数并转发给它的节点，也可以在未提供该参数时将默认值传递给它的节点。

[45] Afterwards, we use the `turtle_tf2_broadcaster` node two times using different names and parameters during launch. This allows us to duplicate the same node without conflicts.

> [45] 随后，我们在启动时使用不同的名称和参数两次调用了 `turtle_tf2_broadcaster` 节点。这使我们能够无冲突地复用同一个节点。

[46] We also start a `turtle_tf2_listener` node and set its `target_frame` parameter that we declared and acquired above.

> [46] 我们还启动了一个 `turtle_tf2_listener` 节点，并为其设置了上面声明并获取的 `target_frame` 参数。

#### 6.4.5 Parameter overrides

[47] Recall that we called the `broadcaster_listener_launch` file in our top-level launch file. In addition to that, we have passed it `target_frame` launch argument as shown below:

> [47] 回想一下，我们在顶层启动文件中调用了 `broadcaster_listener_launch` 文件。除此之外，我们还向它传递了 `target_frame` 启动参数，如下所示：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```python
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'broadcaster_listener_launch.py']),
            launch_arguments={'target_frame': 'carrot1'}.items()
        ),
```

> **说明：** 在顶层启动文件包含子文件时传入 `target_frame` 参数以覆盖默认跟随目标为 `carrot1`。

[48] This syntax allows us to change the default goal target frame to `carrot1`. If you would like `turtle2` to follow `turtle1` instead of the `carrot1`, just remove the line that passes the `target_frame` argument. This will assign `target_frame` its default value, which is `turtle1`.

> [48] 这种语法允许我们将默认的目标坐标系改为 `carrot1`。如果你希望 `turtle2` 跟随 `turtle1` 而不是 `carrot1`，只需删除传递 `target_frame` 参数的那一行。这就会把 `target_frame` 设为它的默认值，即 `turtle1`。

#### 6.4.6 Remapping

[49] Now create a `mimic_launch` file.

> [49] 现在创建一个 `mimic_launch` 文件。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[50] Copy and paste the complete code into the `launch/mimic_launch.py` file:

> [50] 将完整代码复制并粘贴到 `launch/mimic_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtle2/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
    ])
```

> **说明：** 启动 `mimic` 节点并重映射话题，使第二世界的海龟跟随第一世界的 `turtle2`。

[51] This launch file will start the `mimic` node, which will give commands to one turtlesim to follow the other. The node is designed to receive the target pose on the topic `/input/pose`. In our case, we want to remap the target pose from `/turtle2/pose` topic.

> [51] 这个启动文件将启动 `mimic` 节点，该节点会向一个 turtlesim 发送命令以跟随另一个。该节点设计为在 `/input/pose` 话题上接收目标位姿。在我们的场景中，我们希望将目标位姿从 `/turtle2/pose` 话题重映射过来。

[52] Finally, we remap the `/output/cmd_vel` topic to `/turtlesim2/turtle1/cmd_vel`. This way `turtle1` in our `turtlesim2` simulation world will follow `turtle2` in our initial turtlesim world.

> [52] 最后，我们将 `/output/cmd_vel` 话题重映射到 `/turtlesim2/turtle1/cmd_vel`。这样，我们 `turtlesim2` 仿真世界中的 `turtle1` 就会跟随初始 turtlesim 世界中的 `turtle2`。

#### 6.4.7 Config files

[53] Let's now create a file called `turtlesim_rviz_launch`.

> [53] 现在让我们创建一个名为 `turtlesim_rviz_launch` 的文件。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[54] Copy and paste the complete code into the `launch/turtlesim_rviz_launch.py` file:

> [54] 将完整代码复制并粘贴到 `launch/turtlesim_rviz_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', PathJoinSubstitution([
                FindPackageShare('turtle_tf2_py'), 'rviz', 'turtle_rviz.rviz'])],
        ),
    ])
```

> **说明：** 加载 `turtle_tf2_py` 包内预设的 `.rviz` 配置文件并启动 `rviz2` 可视化节点。

[55] This launch file will start the RViz with the configuration file defined in the `turtle_tf2_py` package. This RViz configuration will set the world frame, enable TF visualization, and start RViz with a top-down view.

> [55] 这个启动文件将使用 `turtle_tf2_py` 包中定义的配置文件启动 RViz。该 RViz 配置会设置世界坐标系、启用 TF 可视化，并以俯视图启动 RViz。

#### 6.4.8 Environment Variables

[56] Let's now create the last launch file called `fixed_broadcaster_launch` in our package.

> [56] 现在让我们在包中创建最后一个启动文件，名为 `fixed_broadcaster_launch`。

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[57] Copy and paste the complete code into the `launch/fixed_broadcaster_launch.py` file:

> [57] 将完整代码复制并粘贴到 `launch/fixed_broadcaster_launch.py` 文件中：

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import EnvironmentVariable, LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'node_prefix',
            default_value=[EnvironmentVariable('USER'), '_'],
            description='prefix for node name'
        ),
        Node(
            package='turtle_tf2_py',
            executable='fixed_frame_tf2_broadcaster',
            name=[LaunchConfiguration('node_prefix'), 'fixed_broadcaster'],
        ),
    ])
```

> **说明：** 读取 `USER` 环境变量作为启动参数默认值，动态拼接固定坐标系广播器的节点名前缀。

[58] This launch file shows the way environment variables can be called inside the launch files. Environment variables can be used to define or push namespaces for distinguishing nodes on different computers or robots.

> [58] 这个启动文件展示了如何在启动文件内部调用环境变量。环境变量可用于定义或推送命名空间，以区分不同计算机或机器人上的节点。

**Note**

[59] If you are running the launch file where the `USER` environment variable is not defined (like in the ROS docker file), then you can replace the environment variable reference above with any other word of your liking.

> [59] 如果你在未定义 `USER` 环境变量的环境中运行该启动文件（例如在 ROS docker 文件中），可以将上面的环境变量引用替换为你喜欢的任意其他词。

### 6.5 Running launch files

#### 6.5.1 Update setup.py

[60] Open `setup.py` and add the following lines so that the launch files from the `launch/` folder and configuration file from the `config/` would be installed. The `data_files` field should now look like this:

> [60] 打开 `setup.py` 并添加以下几行，以便安装来自 `launch/` 文件夹的启动文件和来自 `config/` 的配置文件。`data_files` 字段现在应该如下所示：

```python
import os
from glob import glob
from setuptools import setup
...

data_files=[
      ...
      (os.path.join('share', package_name, 'launch'),
         glob('launch/*')),
      (os.path.join('share', package_name, 'config'),
         glob('config/*.yaml')),
      (os.path.join('share', package_name, 'rviz'),
         glob('config/*.rviz')),
   ],
```

> **说明：** 在 `setup.py` 的 `data_files` 中配置安装 `launch`、`config` 和 `rviz` 目录下的资源文件。

#### 6.5.2 Build and run

[61] To finally see the result of our code, build the package and launch the top-level launch file using the following command:

> [61] 为了最终看到我们代码的运行结果，请构建该包并使用以下命令启动顶层启动文件：

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 launch launch_tutorial launch_turtlesim_launch.py
```

> **说明：** 运行 `launch_tutorial` 包中的顶层启动文件以拉起整个多节点仿真系统。

[62] You will now see the two turtlesim simulations started. There are two turtles in the first one and one in the second one. In the first simulation, `turtle2` is spawned in the bottom-left part of the world.

> [62] 现在你会看到两个 turtlesim 仿真都已启动。第一个仿真中有两只海龟，第二个仿真中有一只海龟。在第一个仿真中，`turtle2` 生成在世界的左下角。

[63] Its aim is to reach the `carrot1` frame which is five meters away on the x-axis relative to the `turtle1` frame.

> [63] 它的目标是到达 `carrot1` 坐标系，该坐标系相对于 `turtle1` 坐标系在 x 轴方向偏移 5 米。

[64] The `turtlesim2/turtle1` in the second is designed to mimic the behavior of the `turtle2`.

> [64] 第二个仿真中的 `turtlesim2/turtle1` 被设计为模仿 `turtle2` 的行为。

[65] If you want to control the `turtle1`, run the teleop node.

> [65] 如果你想控制 `turtle1`，请运行键盘遥控节点。

```console
$ ros2 run turtlesim turtle_teleop_key
```

> **说明：** 启动 `turtle_teleop_key` 键盘遥控节点以手动控制 `turtle1` 移动。

[66] As a result, you will see a similar picture:

> [66] 作为结果，你会看到类似下图的效果：

> 〔原文此处有图：images/turtlesim_worlds.png〕

[67] In addition to that, the RViz should have started. It will show all turtle frames relative to the `world` frame, whose origin is at the bottom-left corner.

> [67] 除此之外，RViz 应该也已经启动。它会显示所有海龟坐标系相对于 `world` 坐标系的位置，`world` 坐标系的原点位于左下角。

> 〔原文此处有图：images/turtlesim_rviz.png〕

### 6.6 Summary

[68] In this tutorial, you learned about various tips and practices of managing large projects using ROS 2 launch files.

> [68] 在本教程中，你学习了使用 ROS 2 启动文件管理大型项目的各种技巧和实践。
