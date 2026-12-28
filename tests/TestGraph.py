
from logging import Logger
from logging import getLogger

from human_id import generate_id

from pytest import fixture
from pytest import raises

from tests.TestBase import TestBase

from pygmlparser.Node import Node
from pygmlparser.Graph import Graph
from pygmlparser.exceptions.GMLParseException import GMLParseException


@fixture(name='moduleLogger')
def setUpClass():
    TestBase.setUpLogging()
    moduleLogger: Logger = getLogger(__name__)

    return moduleLogger


@fixture(name='graph')
def setUpGraph():
    graph: Graph = Graph()
    return graph


def testBasicValidate(graph):
    graph.validate(rawIdx=22, nodeId=generate_id())


def testNodeAlreadyExists(graph):

    failNodeId: str = generate_id()
    failNode: Node = Node(id=failNodeId)
    graph.graphNodes[failNodeId] = failNode
    with raises(expected_exception=GMLParseException):
        graph.validate(rawIdx=22, nodeId=failNodeId)
