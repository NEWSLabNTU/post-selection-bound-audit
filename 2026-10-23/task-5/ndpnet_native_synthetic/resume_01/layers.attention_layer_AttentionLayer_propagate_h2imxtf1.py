import typing
from typing import Union

import torch
from torch import Tensor

import torch_geometric.typing
from torch_geometric import is_compiling
from torch_geometric.utils import is_sparse
from torch_geometric.typing import Size, SparseTensor

from layers.attention_layer import *


from typing import List, NamedTuple, Optional, Union

import torch
from torch import Tensor

from torch_geometric import EdgeIndex
from torch_geometric.index import ptr2index
from torch_geometric.utils import is_torch_sparse_tensor
from torch_geometric.typing import SparseTensor


class CollectArgs(NamedTuple):
    q_i: torch.Tensor
    k_j: torch.Tensor
    v_j: torch.Tensor
    r: Optional[torch.Tensor]
    index: torch.Tensor
    ptr: Optional[torch.Tensor]
    dim_size: Optional[int]
    x_dst: torch.Tensor


def collect(
    self,
    edge_index: Union[Tensor, SparseTensor],
    x_dst: torch.Tensor,
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    r: torch.Tensor,
    size: List[Optional[int]],
) -> CollectArgs:

    i, j = (1, 0) if self.flow == 'source_to_target' else (0, 1)

    # Collect special arguments:
    if isinstance(edge_index, Tensor):
        if is_torch_sparse_tensor(edge_index):
            adj_t = edge_index
            if adj_t.layout == torch.sparse_coo:
                edge_index_i = adj_t.indices()[0]
                edge_index_j = adj_t.indices()[1]
                ptr = None
            elif adj_t.layout == torch.sparse_csr:
                ptr = adj_t.crow_indices()
                edge_index_j = adj_t.col_indices()
                edge_index_i = ptr2index(ptr, output_size=edge_index_j.numel())
            else:
                raise ValueError(f"Received invalid layout '{adj_t.layout}'")

        else:
            edge_index_i = edge_index[i]
            edge_index_j = edge_index[j]

            ptr = None
            if not torch.jit.is_scripting() and isinstance(edge_index, EdgeIndex):
                if i == 0 and edge_index.is_sorted_by_row:
                  (ptr, _), _ = edge_index.get_csr()
                elif i == 1 and edge_index.is_sorted_by_col:
                  (ptr, _), _ = edge_index.get_csc()

    elif isinstance(edge_index, SparseTensor):
        adj_t = edge_index
        edge_index_i, edge_index_j, _value = adj_t.coo()
        ptr, _, _ = adj_t.csr()

    else:
        raise NotImplementedError

    # Collect user-defined arguments:
    # (1) - Collect `q_i`:
    if isinstance(q, (tuple, list)):
        assert len(q) == 2
        _q_0, _q_1 = q[0], q[1]
        if isinstance(_q_0, Tensor):
            self._set_size(size, 0, _q_0)
        if isinstance(_q_1, Tensor):
            self._set_size(size, 1, _q_1)
            q_i = self._index_select(_q_1, edge_index_i)
        else:
            q_i = None
    elif isinstance(q, Tensor):
        self._set_size(size, i, q)
        q_i = self._index_select(q, edge_index_i)
    else:
        q_i = None
    # (2) - Collect `k_j`:
    if isinstance(k, (tuple, list)):
        assert len(k) == 2
        _k_0, _k_1 = k[0], k[1]
        if isinstance(_k_0, Tensor):
            self._set_size(size, 0, _k_0)
            k_j = self._index_select(_k_0, edge_index_j)
        else:
            k_j = None
        if isinstance(_k_1, Tensor):
            self._set_size(size, 1, _k_1)
    elif isinstance(k, Tensor):
        self._set_size(size, j, k)
        k_j = self._index_select(k, edge_index_j)
    else:
        k_j = None
    # (3) - Collect `v_j`:
    if isinstance(v, (tuple, list)):
        assert len(v) == 2
        _v_0, _v_1 = v[0], v[1]
        if isinstance(_v_0, Tensor):
            self._set_size(size, 0, _v_0)
            v_j = self._index_select(_v_0, edge_index_j)
        else:
            v_j = None
        if isinstance(_v_1, Tensor):
            self._set_size(size, 1, _v_1)
    elif isinstance(v, Tensor):
        self._set_size(size, j, v)
        v_j = self._index_select(v, edge_index_j)
    else:
        v_j = None

    # Collect default arguments:

    index = edge_index_i
    size_i = size[i] if size[i] is not None else size[j]
    size_j = size[j] if size[j] is not None else size[i]
    dim_size = size_i

    return CollectArgs(
        q_i,
        k_j,
        v_j,
        r,
        index,
        ptr,
        dim_size,
        x_dst,
    )


def propagate(
    self,
    edge_index: Union[Tensor, SparseTensor],
    x_dst: torch.Tensor,
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    r: torch.Tensor,
    size: Size = None,
) -> torch.Tensor:

    # Begin Propagate Forward Pre Hook #########################################
    if not torch.jit.is_scripting() and not is_compiling():
        for hook in self._propagate_forward_pre_hooks.values():
            hook_kwargs = dict(
                x_dst=x_dst,
                q=q,
                k=k,
                v=v,
                r=r,
            )
            res = hook(self, (edge_index, size, hook_kwargs))
            if res is not None:
                edge_index, size, hook_kwargs = res
                x_dst = hook_kwargs['x_dst']
                q = hook_kwargs['q']
                k = hook_kwargs['k']
                v = hook_kwargs['v']
                r = hook_kwargs['r']
    # End Propagate Forward Pre Hook ###########################################

    mutable_size = self._check_input(edge_index, size)

    # Run "fused" message and aggregation (if applicable).
    fuse = False
    if self.fuse:
        if is_sparse(edge_index):
            fuse = True
        elif not torch.jit.is_scripting() and isinstance(edge_index, EdgeIndex):
            if self.SUPPORTS_FUSED_EDGE_INDEX and edge_index.is_sorted_by_col:
                fuse = True

    if fuse:
        raise NotImplementedError("'message_and_aggregate' not implemented")

    else:

        kwargs = self.collect(
            edge_index,
            x_dst,
            q,
            k,
            v,
            r,
            mutable_size,
        )

        # Begin Message Forward Pre Hook #######################################
        if not torch.jit.is_scripting() and not is_compiling():
            for hook in self._message_forward_pre_hooks.values():
                hook_kwargs = dict(
                    q_i=kwargs.q_i,
                    k_j=kwargs.k_j,
                    v_j=kwargs.v_j,
                    r=kwargs.r,
                    index=kwargs.index,
                    ptr=kwargs.ptr,
                )
                res = hook(self, (hook_kwargs, ))
                hook_kwargs = res[0] if isinstance(res, tuple) else res
                if res is not None:
                    kwargs = CollectArgs(
                        q_i=hook_kwargs['q_i'],
                        k_j=hook_kwargs['k_j'],
                        v_j=hook_kwargs['v_j'],
                        r=hook_kwargs['r'],
                        index=hook_kwargs['index'],
                        ptr=hook_kwargs['ptr'],
                        dim_size=kwargs.dim_size,
                        x_dst=kwargs.x_dst,
                    )
        # End Message Forward Pre Hook #########################################

        out = self.message(
            q_i=kwargs.q_i,
            k_j=kwargs.k_j,
            v_j=kwargs.v_j,
            r=kwargs.r,
            index=kwargs.index,
            ptr=kwargs.ptr,
        )

        # Begin Message Forward Hook ###########################################
        if not torch.jit.is_scripting() and not is_compiling():
            for hook in self._message_forward_hooks.values():
                hook_kwargs = dict(
                    q_i=kwargs.q_i,
                    k_j=kwargs.k_j,
                    v_j=kwargs.v_j,
                    r=kwargs.r,
                    index=kwargs.index,
                    ptr=kwargs.ptr,
                )
                res = hook(self, (hook_kwargs, ), out)
                out = res if res is not None else out
        # End Message Forward Hook #############################################

        # Begin Aggregate Forward Pre Hook #####################################
        if not torch.jit.is_scripting() and not is_compiling():
            for hook in self._aggregate_forward_pre_hooks.values():
                hook_kwargs = dict(
                    index=kwargs.index,
                    ptr=kwargs.ptr,
                    dim_size=kwargs.dim_size,
                )
                res = hook(self, (hook_kwargs, ))
                hook_kwargs = res[0] if isinstance(res, tuple) else res
                if res is not None:
                    kwargs = CollectArgs(
                        q_i=kwargs.q_i,
                        k_j=kwargs.k_j,
                        v_j=kwargs.v_j,
                        r=kwargs.r,
                        index=hook_kwargs['index'],
                        ptr=hook_kwargs['ptr'],
                        dim_size=hook_kwargs['dim_size'],
                        x_dst=kwargs.x_dst,
                    )
        # End Aggregate Forward Pre Hook #######################################

        out = self.aggregate(
            out,
            index=kwargs.index,
            ptr=kwargs.ptr,
            dim_size=kwargs.dim_size,
        )

        # Begin Aggregate Forward Hook #########################################
        if not torch.jit.is_scripting() and not is_compiling():
            for hook in self._aggregate_forward_hooks.values():
                hook_kwargs = dict(
                    index=kwargs.index,
                    ptr=kwargs.ptr,
                    dim_size=kwargs.dim_size,
                )
                res = hook(self, (hook_kwargs, ), out)
                out = res if res is not None else out
        # End Aggregate Forward Hook ###########################################

        out = self.update(
            out,
            x_dst=kwargs.x_dst,
        )

    # Begin Propagate Forward Hook ############################################
    if not torch.jit.is_scripting() and not is_compiling():
        for hook in self._propagate_forward_hooks.values():
            hook_kwargs = dict(
                x_dst=x_dst,
                q=q,
                k=k,
                v=v,
                r=r,
            )
            res = hook(self, (edge_index, mutable_size, hook_kwargs), out)
            out = res if res is not None else out
    # End Propagate Forward Hook ##############################################

    return out