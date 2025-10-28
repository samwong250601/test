import sys
import os
import subprocess
import json
from PyQt5.QtWidgets import QApplication, QMainWindow, QSplitter, QTabWidget, QVBoxLayout, QWidget, QAction, QMenuBar, QToolBar, QStatusBar, QMessageBox
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QFont

# 只导入不依赖PyTorch的模块
from utils.logger import Logger

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.logger = Logger()
        self.logger.log_signal.connect(self.show_message)
    
    def init_ui(self):
        # 设置窗口属性
        self.setWindowTitle('YOLO训练工具')
        self.setGeometry(100, 100, 1200, 800)
        
        # 创建菜单栏
        self.create_menu_bar()
        
        # 创建工具栏
        self.create_tool_bar()
        
        # 创建中央部件
        self.create_central_widget()
        
        # 创建状态栏
        self.create_status_bar()
    
    def create_menu_bar(self):
        menu_bar = self.menuBar()
        
        # 文件菜单
        file_menu = menu_bar.addMenu('项目')
        
        new_project_action = QAction('新建项目', self)
        new_project_action.triggered.connect(self.new_project)
        file_menu.addAction(new_project_action)
        
        open_project_action = QAction('打开项目', self)
        open_project_action.triggered.connect(self.open_project)
        file_menu.addAction(open_project_action)
        
        save_project_action = QAction('保存项目', self)
        save_project_action.triggered.connect(self.save_project)
        file_menu.addAction(save_project_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction('退出', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 帮助菜单
        help_menu = menu_bar.addMenu('帮助')
        
        help_doc_action = QAction('帮助文档', self)
        help_doc_action.triggered.connect(self.show_help)
        help_menu.addAction(help_doc_action)
        
        about_action = QAction('关于', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_tool_bar(self):
        tool_bar = QToolBar('工具栏', self)
        self.addToolBar(tool_bar)
        
        start_train_action = QAction('开始训练', self)
        start_train_action.triggered.connect(self.start_training)
        tool_bar.addAction(start_train_action)
        
        stop_train_action = QAction('停止训练', self)
        stop_train_action.triggered.connect(self.stop_training)
        tool_bar.addAction(stop_train_action)
    
    def create_central_widget(self):
        # 创建一个简化版本的UI，不依赖PyTorch
        try:
            # 创建基本的UI结构，但不导入可能依赖PyTorch的模块
            pass
        except Exception as e:
            QMessageBox.critical(self, 'UI错误', f'创建界面时出错: {str(e)}')
            return
        
        # 创建主分割器
        main_splitter = QSplitter(Qt.Horizontal)
        
        # 左侧功能区
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        # 创建标签页
        self.tabs = QTabWidget()
        
        # 导入简化版UI组件（不依赖PyTorch）
        try:
            # 尝试导入UI组件，如果失败则使用占位符
            from ui.dataset_manager import DatasetManagerWidget
            from ui.model_config import ModelConfigWidget
            from ui.train_params import TrainParamsWidget
            from ui.env_manager import EnvManagerWidget
            from ui.train_monitor import TrainMonitorWidget
            
            # 数据集管理标签
            self.dataset_widget = DatasetManagerWidget()
            self.tabs.addTab(self.dataset_widget, '数据集管理')
            
            # 模型配置标签
            self.model_widget = ModelConfigWidget()
            self.tabs.addTab(self.model_widget, '模型配置')
            
            # 训练参数标签
            self.train_params_widget = TrainParamsWidget()
            self.tabs.addTab(self.train_params_widget, '训练参数')
            
            # 环境管理标签
            self.env_widget = EnvManagerWidget()
            self.tabs.addTab(self.env_widget, '环境管理')
            
            # 右侧显示区
            self.monitor_widget = TrainMonitorWidget()
            
        except Exception as e:
            # 如果导入失败，创建简单的占位符标签
            QMessageBox.warning(self, '警告', f'部分UI组件加载失败: {str(e)}\n将使用简化界面。')
            
            # 创建简单的占位符标签
            placeholder_widget = QWidget()
            placeholder_layout = QVBoxLayout(placeholder_widget)
            self.tabs.addTab(placeholder_widget, '配置')
            
            # 创建简单的监控组件
            self.monitor_widget = QWidget()
        
        left_layout.addWidget(self.tabs)
        
        # 添加到分割器
        main_splitter.addWidget(left_widget)
        main_splitter.addWidget(self.monitor_widget)
        
        # 设置分割器比例
        main_splitter.setSizes([400, 800])
        
        # 设置中央部件
        self.setCentralWidget(main_splitter)
    
    def create_status_bar(self):
        self.statusBar = QStatusBar()
        self.statusBar.showMessage('就绪')
        self.setStatusBar(self.statusBar)
    
    def new_project(self):
        # 新建项目逻辑
        self.show_message('新建项目功能开发中')
    
    def open_project(self):
        # 打开项目逻辑
        self.show_message('打开项目功能开发中')
    
    def save_project(self):
        # 保存项目逻辑
        self.show_message('保存项目功能开发中')
    
    def show_help(self):
        # 显示帮助文档
        QMessageBox.information(self, '帮助文档', 'YOLO训练工具使用说明\n\n请参考用户手册获取详细使用方法。')
    
    def show_about(self):
        # 显示关于信息
        QMessageBox.about(self, '关于', 'YOLO训练工具 v1.0.1\n\n基于PyTorch和YOLO系列的Windows图形化训练工具。')
    
    def start_training(self):
        # 使用子进程启动训练
        try:
            # 构建训练配置
            config = {
                'project': 'runs/train',
                'name': 'exp',
                'epochs': 100,
                'batch_size': 16
            }
            
            # 调用后端训练脚本
            python_exe = sys.executable
            backend_script = os.path.join(os.path.dirname(__file__), 'train_backend.py')
            
            self.show_message(f'启动训练后端: {backend_script}')
            
            # 启动后端进程
            self.train_process = subprocess.Popen(
                [python_exe, backend_script, '--action', 'train', '--config', json.dumps(config)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # 读取输出
            stdout, stderr = self.train_process.communicate()
            
            if stdout:
                try:
                    result = json.loads(stdout.strip())
                    self.show_message(f'训练后端: {result.get("message", "未知状态")}')
                except:
                    self.show_message(f'训练后端输出: {stdout.strip()}')
            
            if stderr:
                self.show_message(f'训练后端错误: {stderr.strip()}')
                
        except Exception as e:
            self.show_message(f'启动训练失败: {str(e)}')
            QMessageBox.critical(self, '训练错误', f'无法启动训练后端: {str(e)}')
    
    def stop_training(self):
        # 停止训练逻辑
        try:
            # 对于线程模式的训练
            if hasattr(self, 'train_thread') and hasattr(self.train_thread, 'isRunning') and self.train_thread.isRunning():
                self.train_thread.terminate()
                self.show_message('训练已停止')
            # 对于进程模式的训练，需要添加进程管理逻辑
            elif hasattr(self, 'train_process') and self.train_process.poll() is None:
                self.train_process.terminate()
                self.train_process.wait(timeout=5)
                self.show_message('训练进程已终止')
            else:
                self.show_message('没有正在进行的训练')
        except Exception as e:
            self.show_message(f'停止训练失败: {str(e)}')
    
    def show_message(self, message):
        # 显示消息到状态栏
        self.statusBar.showMessage(message)
        # 同时显示到日志窗口
        self.monitor_widget.append_log(message)

class TrainThread(QThread):
    update_signal = pyqtSignal(dict)
    log_signal = pyqtSignal(str)
    
    def __init__(self, model_type, data_path, epochs, batch_size):
        super().__init__()
        self.model_type = model_type
        self.data_path = data_path
        self.epochs = epochs
        self.batch_size = batch_size
    
    def run(self):
        # 训练逻辑将在实际实现中完成
        try:
            self.log_signal.emit(f'开始训练模型: {self.model_type}')
            self.log_signal.emit(f'数据集路径: {self.data_path}')
            self.log_signal.emit(f'训练参数: epochs={self.epochs}, batch_size={self.batch_size}')
            
            # 模拟训练过程
            for epoch in range(1, self.epochs + 1):
                # 模拟进度
                for batch in range(self.batch_size):
                    # 发送更新信号
                    metrics = {
                        'epoch': epoch,
                        'box_loss': 0.5 - (epoch * 0.02),
                        'obj_loss': 0.3 - (epoch * 0.01),
                        'cls_loss': 0.2 - (epoch * 0.005),
                        'map50': 0.1 + (epoch * 0.02),
                        'map50_95': 0.05 + (epoch * 0.015)
                    }
                    self.update_signal.emit(metrics)
                    self.log_signal.emit(f'Epoch {epoch}/{self.epochs}, Batch {batch+1}/{self.batch_size}: Box loss {metrics["box_loss"]:.4f}')
                    # 暂停一下模拟训练过程
                    self.msleep(100)
            
            self.log_signal.emit('训练完成!')
        except Exception as e:
            self.log_signal.emit(f'训练错误: {str(e)}')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())